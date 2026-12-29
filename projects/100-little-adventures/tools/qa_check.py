#!/usr/bin/env python3
"""Automated quality-assurance checks for the 100 Little Adventures deliverables.

Checks content integrity, PDF structure (pages, fonts, outlines, per-story text,
Urdu presence), DOCX structure (headings, tables, RTL runs), cover images, and
file-size limits. Writes output/QA_SUMMARY.txt and exits non-zero on failure.
"""
import json
import re
import zipfile
from pathlib import Path

from docx import Document
import pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
DATA = ROOT / "content" / "stories.json"

results = []
fails = []


def check(name, ok, detail=""):
    results.append((name, ok, detail))
    if not ok:
        fails.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


def main():
    # ---------- content ----------
    stories = json.loads(DATA.read_text(encoding="utf-8"))
    stories.sort(key=lambda s: s["number"])
    check("stories.count==100", len(stories) == 100, f"{len(stories)}")
    nums = [s["number"] for s in stories]
    check("stories.sequential", nums == list(range(1, 101)))
    check("stories.unique_titles",
          len({s["title_en"] for s in stories}) == 100 and
          len({s["title_ur"] for s in stories}) == 100)
    cats = {}
    for s in stories:
        cats[s["category"]] = cats.get(s["category"], 0) + 1
    check("stories.categories==12", len(cats) == 12, json.dumps(cats, sort_keys=True))
    ok_q = all(len(s["questions"]) == 3 and s["reflect"] and s["activity"] for s in stories)
    check("stories.questions/reflection/activity", ok_q)
    ok_ur = all(sum(1 for c in s["body_ur"] if "\u0600" <= c <= "\u06FF") > 400 for s in stories)
    check("stories.urdu_complete", ok_ur)
    en_words = sum(len(s["body_en"].split()) for s in stories)
    check("stories.en_wordcount>=20000", en_words >= 20000, f"{en_words} words")
    openings = [s["body_en"].strip()[:40] for s in stories]
    check("stories.openings_varied", len(set(openings)) == 100)

    # ---------- PDF ----------
    pdf_path = OUT / "100_Little_Adventures_Bilingual.pdf"
    check("pdf.exists", pdf_path.exists())
    size_mb = pdf_path.stat().st_size / 1e6
    check("pdf.size<25MB", size_mb < 25, f"{size_mb:.2f} MB")
    rd = PdfReader(str(pdf_path))
    n = len(rd.pages)
    check("pdf.pages>=180", n >= 180, f"{n} pages")
    def _count_outline(ol):
        total = 0
        for it in ol:
            total += _count_outline(it) if isinstance(it, list) else 1
        return total
    n_outline = _count_outline(rd.outline)
    check("pdf.outline_present>=112", n_outline >= 112, f"{n_outline} outline entries")
    fonts = set()
    for pno in (0, 20, 100):
        try:
            res = rd.pages[pno].get("/Resources", {})
            for f in (res.get("/Font") or {}).values():
                fo = f.get_object()
                fonts.add(str(fo.get("/BaseFont", "")))
        except Exception:
            pass
    check("pdf.fonts_embedded", any("Naskh" in f or "NotoNaskh" in f for f in fonts),
          ",".join(sorted(fonts)))
    # per-story text presence (match exact uppercase titles + level meta line)
    doc_pdf = pdfium.PdfDocument(str(pdf_path))
    page_text = []
    for i in range(n):
        t = doc_pdf[i].get_textpage().get_text_range()
        page_text.append(re.sub(r"\s+", " ", t))
    missing_stories, low_urdu = [], []
    story_page = {}
    for s in stories:
        tnorm = re.sub(r"\s+", " ", s["title_en"].upper()).strip()
        for i, t in enumerate(page_text):
            if tnorm in t and re.search(r"LEVEL\s+\d\s*·?\s*AGES", t):
                story_page[s["number"]] = i
                break
        else:
            missing_stories.append(s["number"])
    check("pdf.all_100_story_headers_found", not missing_stories,
          f"missing={missing_stories[:10]}")
    # urdu across each story's full page span (header page up to next header)
    starts = [story_page[s["number"]] for s in stories if s["number"] in story_page]
    for idx, s in enumerate(stories):
        if s["number"] not in story_page:
            continue
        a = story_page[s["number"]]
        b = starts[idx + 1] if idx + 1 < len(starts) else min(a + 4, n)
        urdu = sum(sum(1 for c in doc_pdf[p].get_textpage().get_text_range()
                       if "\u0600" <= c <= "\u06FF") for p in range(a, b))
        if urdu < 400:
            low_urdu.append((s["number"], a + 1, urdu))
    check("pdf.urdu_extractable_every_story", not low_urdu,
          f"low={low_urdu[:6]}")
    seq = [story_page[k] for k in sorted(story_page) if k in story_page]
    check("pdf.story_pages_in_order", seq == sorted(seq) and len(seq) == 100,
          f"first={seq[:3]} last={seq[-3:]}")
    check("pdf.no_blank_interior_pages",
          all(len(page_text[i].strip()) > 10 for i in range(1, n - 1)))

    # ---------- DOCX ----------
    dx_path = OUT / "100_Little_Adventures_Editable.docx"
    check("docx.exists", dx_path.exists())
    check("docx.size<25MB", dx_path.stat().st_size / 1e6 < 25,
          f"{dx_path.stat().st_size/1e6:.2f} MB")
    d = Document(str(dx_path))
    h2 = [p.text for p in d.paragraphs if p.style.name == "Heading 2"]
    story_heads = [t for t in h2 if t.startswith("Story ")]
    check("docx.100_story_headings", len(story_heads) == 100, f"{len(story_heads)}")
    nums_ok = [t.split("—")[0].strip() for t in story_heads] == [f"Story {i}" for i in range(1, 101)]
    check("docx.story_headings_sequential", nums_ok)
    check("docx.tables_present", len(d.tables) >= 102, f"{len(d.tables)} tables")
    xml = d.element.xml
    check("docx.rtl_urdu_runs", 'w:rtl' in xml and "bidi" in xml)
    with zipfile.ZipFile(str(dx_path)) as z:
        bad = z.testzip()
    check("docx.zip_integrity", bad is None)

    # ---------- covers ----------
    for f, minw in [("100_Little_Adventures_Cover.png", 1500),
                    ("100_Little_Adventures_Back_Cover.png", 1500)]:
        p = OUT / f
        check(f"cover.{f}.exists", p.exists())
        if p.exists():
            im = Image.open(p)
            check(f"cover.{f}.dimensions", im.width >= minw and im.height >= 2400,
                  f"{im.width}x{im.height}")
            check(f"cover.{f}.size<8MB", p.stat().st_size / 1e6 < 8,
                  f"{p.stat().st_size/1e6:.2f} MB")

    # ---------- summary ----------
    npass = sum(1 for _, ok, _ in results if ok)
    lines = ["QA SUMMARY — 100 Little Adventures", "=" * 40]
    for name, ok, detail in results:
        lines.append(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    lines.append("")
    lines.append(f"{npass}/{len(results)} checks passed")
    (OUT / "QA_SUMMARY.txt").write_text("\n".join(lines), encoding="utf-8")
    print(f"\n{npass}/{len(results)} checks passed -> output/QA_SUMMARY.txt")
    if fails:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
