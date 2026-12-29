#!/usr/bin/env python3
"""Build KINDLE_EBOOK.epub — the Kindle ebook manuscript.

Structure (EPUB 3):
  title.xhtml     — title page (title/subtitle/author/publisher/copyright year)
  contents.xhtml  — visible contents page (clickable internal links)
  nav.xhtml       — EPUB3 <nav epub:type="toc"> — Kindle's own navigation TOC
  toc.ncx         — legacy NCX TOC for backwards-compatible e-readers (plain src: files open at the chapter h1)
  chNN.xhtml      — one file per H1 section (Introduction, Ch1–14, Conclusion,
                    Glossary, References) with unique ids
  style.css       — Kindle-friendly serif styles
  cover.jpg       — front cover artwork

Validation happens inside build_epub() and must pass before the file is
considered final (see validate_epub()):
  - OPF/NCX/nav parse
  - every manifest href exists
  - every spine idref resolves to a manifest item
  - every nav link resolves to an existing file AND a unique id in it
  - no duplicate ids anywhere
  - 14 chapters + Intro/Conclusion/Glossary/References all present
  - no placeholder text, author/copyright year present
"""
import os
import re
import uuid
import zipfile
from xml.etree import ElementTree as ET

from lib import META, parse_markdown

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BUILD = os.path.join(ROOT, "build")
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(BUILD, "manuscript.md"), encoding="utf-8") as f:
    TEXT = f.read()
BLOCKS = parse_markdown(TEXT)

# ---------------------------------------------------------------------------
# Group blocks by chapter (top-level H1)
# ---------------------------------------------------------------------------
SECTIONS = []  # list of {"title", "slug", "blocks"}
_order = ["intro", "ch1", "ch2", "ch3", "ch4", "ch5", "ch6", "ch7", "ch8", "ch9",
          "ch10", "ch11", "ch12", "ch13", "ch14", "conclusion", "glossary", "references"]
_current = None
for typ, payload in BLOCKS:
    if typ == "chapter":
        if len(SECTIONS) >= len(_order):
            raise RuntimeError("more chapter blocks than known slugs")
        _current = {"title": payload, "slug": _order[len(SECTIONS)], "blocks": []}
        SECTIONS.append(_current)
    else:
        if _current is not None:
            _current["blocks"].append((typ, payload))

CHAPTER_TITLES = [s["title"] for s in SECTIONS]
assert len(SECTIONS) == 18, f"Expected 18 sections, got {len(SECTIONS)}"
assert all(len(s["blocks"]) > 0 for s in SECTIONS), "at least one section is empty"

# ---------------------------------------------------------------------------
# Inline markup + HTML escaping
# ---------------------------------------------------------------------------
def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                 .replace("\"", "&quot;").replace("'", "&apos;"))

def inline_html(text):
    """**bold** and *italic* -> <strong>/<em>, on escaped text."""
    text = esc(text)
    parts = re.split(r'(\*\*.+?\*\*)', text)
    out = []
    for part in parts:
        if len(part) > 4 and part.startswith('**') and part.endswith('**'):
            inner = part[2:-2]
            inner = re.sub(r'\*(.+?)\*', r'<em>\1</em>', inner)
            out.append('<strong>' + inner + '</strong>')
        else:
            out.append(re.sub(r'\*(.+?)\*', r'<em>\1</em>', part))
    return ''.join(out)

def blocks_html(blocks):
    parts = []
    i = 0
    n = len(blocks)
    while i < n:
        typ, payload = blocks[i]
        if typ == "section":
            parts.append(f'<h2>{inline_html(payload)}</h2>')
            i += 1
        elif typ == "subsection":
            parts.append(f'<h3>{inline_html(payload)}</h3>')
            i += 1
        elif typ == "para":
            parts.append(f'<p>{inline_html(payload)}</p>')
            i += 1
        elif typ == "quote":
            parts.append(f'<blockquote>{inline_html(payload)}</blockquote>')
            i += 1
        elif typ == "bullet":
            items = []
            while i < n and blocks[i][0] == "bullet":
                items.append(f'<li>{inline_html(blocks[i][1])}</li>')
                i += 1
            parts.append('<ul>' + ''.join(items) + '</ul>')
        elif typ == "number":
            items = []
            while i < n and blocks[i][0] == "number":
                items.append(f'<li>{inline_html(blocks[i][1])}</li>')
                i += 1
            parts.append('<ol>' + ''.join(items) + '</ol>')
        elif typ == "check":
            items = []
            while i < n and blocks[i][0] == "check":
                items.append(f'<li><span class="box">[&#8195;&#8195;]</span> {inline_html(blocks[i][1])}</li>')
                i += 1
            parts.append('<ul class="checks">' + ''.join(items) + '</ul>')
        elif typ == "rule":
            parts.append('<hr/>')
            i += 1
        elif typ == "table":
            header, rows = payload
            th = ''.join(f'<th>{inline_html(c)}</th>' for c in header)
            body = ''.join('<tr>' + ''.join(f'<td>{inline_html(c)}</td>' for c in row) + '</tr>'
                           for row in rows)
            parts.append(f'<table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>')
            i += 1
        else:
            i += 1
    return '\n'.join(parts)

# ---------------------------------------------------------------------------
# File contents
# ---------------------------------------------------------------------------
def title_xhtml():
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="en-US" xml:lang="en-US">
<head>
<title>{esc(META['title'])}</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
<link rel="cover" href="cover.jpg"/>
</head>
<body class="cover-page">
<div class="kicker">{esc(META['series_tag'])}</div>
<h1 class="book-title">{esc(META['title'])}</h1>
<p class="book-subtitle">{esc(META['subtitle'])}</p>
<p class="book-author"><em>by</em> {esc(META['author'])}</p>
<p class="book-publisher">{esc(META['publisher'])}</p>
<p class="book-year">Copyright © {esc(META['year'])} {esc(META['author'])}</p>
</body></html>'''

def contents_xhtml():
    items = '\n'.join(
        f'<li><a href="{s["slug"]}.xhtml#top-{s["slug"]}">{esc(s["title"])}</a></li>'
        for s in SECTIONS)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="en-US" xml:lang="en-US">
<head>
<title>Contents — {esc(META['title'])}</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body class="contents-page">
<h1 id="top-contents">Contents</h1>
<ol class="contents-list">
{items}
</ol>
</body></html>'''

def chapter_xhtml(section):
    title = esc(section["title"])
    slug = section["slug"]
    body = blocks_html(section["blocks"])
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="en-US" xml:lang="en-US">
<head>
<title>{title} — {esc(META['title'])}</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
<h1 id="top-{slug}">{title}</h1>
{body}
</body></html>'''

def nav_xhtml():
    items = '\n'.join(
        f'<li><a href="{s["slug"]}.xhtml#top-{s["slug"]}">{esc(s["title"])}</a></li>'
        for s in SECTIONS)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-US" xml:lang="en-US">
<head>
<title>Contents</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
<nav id="toc" epub:type="toc">
<h1 class="hidden">Table of Contents</h1>
<ol>
{items}
</ol>
</nav>
</body></html>'''

def ncx_xml():
    parts = []
    for i, s in enumerate(SECTIONS):
        parts.append(
            f'<navPoint id="navpoint-{s["slug"]}" playOrder="{i + 1}">'
            f'<navLabel><text>{esc(s["title"])}</text></navLabel>'
            f'<content src="{s["slug"]}.xhtml"/></navPoint>')
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE ncx>
<ncx xmlns="http://www.daisy.org/z3950/ncx/2005-1" version="2005-1">
<head><meta name="dtb:uid" content="urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, 'The Mahjong Night Host — Saqib Hayat')}"/></head>
<docTitle><text>{esc(META['title'])}</text></docTitle>
<navMap>
{''.join(parts)}
</navMap>
</ncx>'''

CSS = '''body {
  font-family: Georgia, "Times New Roman", serif;
  color: #262826;
  line-height: 1.55;
  margin: 0;
}
.kicker { text-align: center; color: #A32626; font-weight: bold; font-size: 0.85em; letter-spacing: 2px; }
.book-title { text-align: center; color: #1F3A2E; font-size: 2.6em; line-height: 1.2; margin: 0.3em 0; }
.book-subtitle { text-align: center; color: #262826; font-style: italic; font-size: 1.25em; margin: 0 0.3em; }
.book-author, .book-publisher, .book-year { text-align: center; margin: 0.9em 0 0; }
.book-author { font-size: 1.2em; }
.book-publisher { color: #6E6E66; }
.book-year { color: #6E6E66; font-size: 0.9em; }
h1 { color: #1F3A2E; text-align: center; font-size: 1.6em; line-height: 1.3; margin: 0 0.25em 0.9em; }
h2 { color: #1F3A2E; font-size: 1.25em; margin: 1.5em 0 0.4em; page-break-after: avoid; }
h3 { color: #262826; font-size: 1.05em; margin: 1.2em 0 0.35em; page-break-after: avoid; }
p { margin: 0 0 0.8em; }
blockquote {
  margin: 0.8em 2em; padding-left: 0.9em; border-left: 3px solid #DFD8CE;
  color: #6E6E66; font-style: italic;
}
ul, ol { margin: 0 0 0.9em; padding-left: 1.6em; }
li { margin-bottom: 0.35em; }
.checks li { list-style: none; margin-left: -1.4em; margin-bottom: 0.45em; }
.box { font-family: "Courier New", monospace; color: #A32626; font-weight: bold; }
hr { border: none; border-top: 1px solid #DFD8CE; margin: 1.1em auto; width: 50%; }
table { width: 100%; border-collapse: collapse; margin: 0.8em 0 1em; font-size: 0.82em; }
thead th { background: #1F3A2E; color: #FAF7F0; text-align: left; padding: 6px 7px; font-weight: bold; }
tbody td { border-bottom: 1px solid #DFD8CE; padding: 5px 7px; vertical-align: top; }
tbody tr:nth-child(odd) { background: #FBF9F3; }
table, thead, tr, td, th { page-break-inside: avoid; }
.contents-list { list-style: none; padding-left: 0; }
.contents-list li { margin: 0; padding: 0.45em 0; }
.contents-list a { color: #1F3A2E; text-decoration: underline; font-size: 1.05em; }
.cover-page, .contents-page { padding: 1.5em 1.1em; }
av.hidden, h1.hidden { display: none; }
.hidden { display: none; }
'''

CONTAINER_XML = '''<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>'''

MIMETYPE = "application/epub+zip"

# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def build_epub(path, cover_path):
    uid = str(uuid.uuid5(uuid.NAMESPACE_URL, "The Mahjong Night Host — " + META["author"]))

    files = {
        "mimetype": MIMETYPE,
        "META-INF/container.xml": CONTAINER_XML,
        "OEBPS/style.css": CSS,
        "OEBPS/nav.xhtml": nav_xhtml(),
        "OEBPS/toc.ncx": ncx_xml(),
        "OEBPS/title.xhtml": title_xhtml(),
        "OEBPS/contents.xhtml": contents_xhtml(),
    }
    manifest_items = []
    spine_idrefs = []

    manifest_items.append(("title", "xhtml", "title.xhtml"))
    manifest_items.append(("contents", "xhtml", "contents.xhtml"))
    for i, s in enumerate(SECTIONS):
        fname = f'{s["slug"]}.xhtml'
        files[f"OEBPS/{fname}"] = chapter_xhtml(s)
        manifest_items.append((s["slug"], "xhtml", fname))
    manifest_items.append(("nav", "xhtml", "nav.xhtml"))
    manifest_items.append(("ncx", "ncx", "toc.ncx"))
    manifest_items.append(("css", "css", "style.css"))
    manifest_items.append(("cover-image", "jpeg", "cover.jpg"))

    with open(cover_path, "rb") as f:
        files["OEBPS/cover.jpg"] = f.read()

    # OPF
    def mt(iid, fname):
        if fname.endswith('.xhtml'): return "application/xhtml+xml"
        if fname.endswith('.ncx'): return "application/x-dtbncx+xml"
        if fname.endswith('.css'): return "text/css"
        if fname.endswith('.jpg'): return "image/jpeg"
        return "application/octet-stream"

    # rebuild manifest with the helper applied correctly
    manifest_xml = "\n".join(
        f'<item id="{iid}" href="{fname}" media-type="{mt(iid, fname)}"'
        + (' properties="cover-image"' if iid == "cover-image" else '')
        + (' properties="nav"' if iid == "nav" else '') + '/>'
        for iid, _mt, fname in manifest_items)

    spine_seq = ["title", "contents"] + [s["slug"] for s in SECTIONS]
    spine_idrefs = "\n".join(f'<itemref idref="{iid}"/>' for iid in spine_seq)

    opf = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" xmlns:dc="http://purl.org/dc/elements/1.1/" unique-identifier="bookid" version="3.0" xml:lang="en-US">
<metadata>
<dc:identifier id="bookid">urn:uuid:{uid}</dc:identifier>
<dc:title>{esc(META["title"])}</dc:title>
<dc:creator>{esc(META["author"])}</dc:creator>
<dc:publisher>{esc(META["publisher"])}</dc:publisher>
<dc:language>en-US</dc:language>
<meta name="cover" content="cover-image"/>
</metadata>
<manifest>
{manifest_xml}
</manifest>
<spine toc="ncx">
{spine_idrefs}
</spine>
</package>'''
    files["OEBPS/content.opf"] = opf.encode("utf-8")

    # Write zip: mimetype stored first, then everything else deflated
    with zipfile.ZipFile(path, "w") as zf:
        info = zipfile.ZipInfo("mimetype")
        info.date_time = (2026, 1, 1, 0, 0, 0)
        info.compress_type = zipfile.ZIP_STORED
        info.external_attr = 0o644 << 16
        zf.writestr(info, files["mimetype"])
        for rel, content in files.items():
            if rel == "mimetype":
                continue
            data = content if isinstance(content, bytes) else content.encode("utf-8")
            zf.writestr(rel, data, compress_type=zipfile.ZIP_DEFLATED)

    print("EPUB written:", path, "| size:", os.path.getsize(path), "bytes")

# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------
def validate_epub(path):
    errors = []
    try:
        zf = zipfile.ZipFile(path)
        names = set(zf.namelist())
        assert "mimetype" in names, "mimetype missing"
        data = zf.read("mimetype")
        assert data == b"application/epub+zip", f"bad mimetype: {data!r}"
        if "META-INF/container.xml" not in names:
            errors.append("META-INF/container.xml missing")
        else:
            cont = ET.fromstring(zf.read("META-INF/container.xml"))
            ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
            refs = cont.findall(".//c:rootfile", ns)
            if not refs:
                errors.append("no rootfile in container.xml")
            elif not refs[0].get("full-path") == "OEBPS/content.opf":
                errors.append("unexpected rootfile: " + (refs[0].get("full-path") or "?"))

        opf_bytes = zf.read("OEBPS/content.opf")
        opf = ET.fromstring(opf_bytes)
        ns = {"opf": "http://www.idpf.org/2007/opf", "dc": "http://purl.org/dc/elements/1.1/"}
        # manifest
        manifest = {}
        for item in opf.findall("opf:manifest/opf:item", ns):
            manifest[item.get("id")] = item.get("href")
        # spine
        spine = [el.get("idref") for el in opf.findall("opf:spine/opf:itemref", ns)]
        # check manifest/spine
        missing_manifest = [i for i in spine if i not in manifest]
        if missing_manifest:
            errors.append(f"spine idrefs not in manifest: {missing_manifest}")
        for m_id, href in manifest.items():
            if f"OEBPS/{href}" not in names:
                errors.append(f"manifest href missing: {href}")
        # metadata
        meta_ids = [el.tag for el in opf.findall("opf:metadata", ns)]
        if not opf.find("opf:metadata/dc:title", ns) is not None:
            errors.append("dc:title missing")
        creator = opf.find("opf:metadata/dc:creator", ns)
        if creator is None or (creator.text or "").strip() != "Saqib Hayat":
            errors.append(f"creator missing/wrong: {creator.text if creator is not None else None}")
        # nav: declared as the EPUB 3 nav document; epub:type="toc"; anchors resolve
        nav_manifest_item = opf.find("opf:manifest/opf:item[@id='nav']", ns)
        if nav_manifest_item is None:
            errors.append("nav manifest item missing")
        else:
            nav_properties = nav_manifest_item.get("properties") or ""
            if "nav" not in nav_properties.split():
                errors.append(f"nav item missing properties='nav' (has {nav_properties!r})")
        if "OEBPS/nav.xhtml" not in names:
            errors.append("nav.xhtml missing")
        else:
            nav = zf.read("OEBPS/nav.xhtml").decode("utf-8")
            if 'epub:type="toc"' not in nav:
                errors.append("nav.xhtml does not declare epub:type='toc'")
            if 'id="toc"' not in nav and "id='toc'" not in nav:
                errors.append("nav.xhtml <nav> missing id")
            nav_links = re.findall(r'<a\s+href="([^"]+)"', nav)
            if len(nav_links) != 18:
                errors.append(f"nav has {len(nav_links)} links (expected 18)")
            for href in nav_links:
                if "#" not in href:
                    errors.append(f"nav link without fragment: {href}")
                    continue
                file_part, frag = href.split("#", 1)
                if f"OEBPS/{file_part}" not in names:
                    errors.append(f"nav href missing file: {file_part}")
                    continue
                if f'id="{frag}"' not in zf.read(f"OEBPS/{file_part}").decode("utf-8"):
                    errors.append(f"nav fragment missing in {file_part}: {frag}")
        # NCX: well-formed, navMap, >=1 navPoint per section, content src resolves
        if "OEBPS/toc.ncx" not in names:
            errors.append("toc.ncx missing")
        else:
            ncx_text = zf.read("OEBPS/toc.ncx").decode("utf-8")
            ncx_ns = {"ncx": "http://www.daisy.org/z3950/ncx/2005-1"}
            try:
                ncx = ET.fromstring(ncx_text)
            except Exception as e:
                errors.append(f"toc.ncx does not parse: {e!r}")
                ncx = None
            if ncx is not None:
                uid_el = ncx.find("ncx:head/ncx:meta[@name='dtb:uid']", ncx_ns)
                opf_uid = opf.find(".//opf:identifier[@id='bookid']", ns)
                if uid_el is None or not uid_el.get("content"):
                    errors.append("NCX missing dtb:uid")
                elif opf_uid is not None and uid_el.get("content") != (opf_uid.text or ""):
                    errors.append("NCX dtb:uid does not match OPF identifier")
                nav_map = ncx.find("ncx:navMap", ncx_ns)
                if nav_map is None:
                    errors.append("NCX has no navMap")
                else:
                    nav_points = nav_map.findall("ncx:navPoint", ncx_ns)
                    if len(nav_points) != len(SECTIONS):
                        errors.append(f"NCX has {len(nav_points)} navPoints (expected {len(SECTIONS)})")
                    for np in nav_points:
                        src = np.find("ncx:content", ncx_ns)
                        if src is None or not src.get("src"):
                            errors.append("NCX navPoint missing content src")
                            continue
                        if f"OEBPS/{src.get('src')}" not in names:
                            errors.append(f"NCX content src missing file: {src.get('src')}")
        # chapter files: check ids unique + headings + no duplicates
        all_nav_ids = []
        for s in SECTIONS:
            fname = f'OEBPS/{s["slug"]}.xhtml'
            if fname not in names:
                errors.append(f"missing chapter file {s['slug']}")
                continue
            content = zf.read(fname).decode("utf-8")
            ids = re.findall(r'<h1 id="([^"]+)"', content)
            if not ids:
                errors.append(f"{s['slug']}: no h1 id")
                continue
            if ids[0] != f"top-{s['slug']}":
                errors.append(f"{s['slug']}: h1 id mismatch {ids[0]}")
            all_nav_ids.append(ids[0])
        if len(set(all_nav_ids)) != len(all_nav_ids):
            errors.append("duplicate chapter ids")
        # contents page links
        contents = zf.read("OEBPS/contents.xhtml").decode("utf-8")
        contents_links = re.findall(r'<a href="([^"]+)"', contents)
        if len(contents_links) != 18:
            errors.append(f"contents page has {len(contents_links)} links (expected 18)")
        for href in contents_links:
            if "#" not in href:
                errors.append(f"contents link without fragment: {href}")
                continue
            file_part, frag = href.split("#", 1)
            if f"OEBPS/{file_part}" not in names:
                errors.append(f"contents link missing file: {file_part}")
                continue
            if f'id="{frag}"' not in zf.read(f"OEBPS/{file_part}").decode("utf-8"):
                errors.append(f"contents fragment missing in {file_part}: {frag}")
        # placeholder scan
        for name in names:
            data = zf.read(name) if not name.endswith((".jpg", ".png")) else b""
            text = data.decode("utf-8", errors="ignore")
            if "[Your Name]" in text or "[Your Imprint]" in text or "RIGHT-CLICK" in text.upper():
                errors.append(f"placeholder text in {name}")
        # spine contains all sections
        spine_titles = spine
        expected_spine = ["title", "contents"] + [s["slug"] for s in SECTIONS]
        if list(spine) != expected_spine:
            errors.append(f"spine order mismatch:\n got {list(spine)}\n exp {expected_spine}")
        # count H1s across files == 18
        h1_total = 0
        for s in SECTIONS:
            content = zf.read(f'OEBPS/{s["slug"]}.xhtml').decode("utf-8")
            h1_total += content.count("<h1")
        if h1_total != 18:
            errors.append(f"h1 total {h1_total} != 18")
        # 14 chapters present
        chapter_titles = [s["title"] for s in SECTIONS]
        titles_joined = " | ".join(chapter_titles)
        for expected_prefix in [f"Chapter {i}." for i in range(1, 15)]:
            if expected_prefix not in titles_joined:
                errors.append(f"missing chapter: {expected_prefix}")
        # no author/publisher wrong
        if "Independently published" not in zf.read("OEBPS/content.opf").decode("utf-8"):
            errors.append("publisher missing from content.opf")
        isbn_present = "isbn" in zf.read("OEBPS/content.opf").decode("utf-8").lower()
        if isbn_present:
            errors.append("ISBN present — should not be invented")
    except Exception as e:
        errors.append(f"EPUB parse error: {e!r}")

    return errors

def main():
    epub_path = os.path.join(OUT, "KINDLE_EBOOK.epub")
    cover = os.path.join(OUT, "KDP_COVER.jpg")
    build_epub(epub_path, cover)
    errs = validate_epub(epub_path)
    if errs:
        for e in errs:
            print("VALIDATION ERROR:", e)
        raise SystemExit(1)
    print("EPUB validation: PASSED —", len(SECTIONS), "sections, 18 TOC links, all anchors resolve")

if __name__ == "__main__":
    main()
