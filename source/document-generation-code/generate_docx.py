# -*- coding: utf-8 -*-
"""Generate matching editable DOCX edition using python-docx:
product/Wedding-Photographers-Difficult-Conversations-Kit.docx
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import PRODUCT_META, DISCLAIMER_TEXT, QUICK_START_SECTIONS, ALL_CATEGORIES, get_all_templates

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

INK = RGBColor(0x1F, 0x24, 0x21)
ESPRESSO = RGBColor(0x4A, 0x42, 0x3B)
GOLD = RGBColor(0xB0, 0x8D, 0x57)
MUTED = RGBColor(0x6B, 0x65, 0x5E)

HEX_INK = "1F2421"
HEX_GOLD = "B08D57"
HEX_LINEN = "FAF8F5"
HEX_LINEN_ALT = "F4EFE8"
HEX_STONE = "DFD8CE"
HEX_ESPRESSO = "4A423B"

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PRODUCT_DIR = os.path.join(ROOT, "product")
os.makedirs(PRODUCT_DIR, exist_ok=True)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_borders(cell, left=None, top=None, right=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side, spec in (("left", left), ("top", top), ("right", right), ("bottom", bottom)):
        if spec is None:
            continue
        val, sz, color = spec
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)


def set_cell_margins(cell, top=80, bottom=80, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_page_number_field(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def build_docx():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.70)
        section.bottom_margin = Inches(0.70)
        section.left_margin = Inches(0.68)
        section.right_margin = Inches(0.68)
        section.different_first_page_header_footer = True

        hdr = section.header
        hp = hdr.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        hr = hp.add_run("THE WEDDING PHOTOGRAPHER'S DIFFICULT CONVERSATIONS KIT    |    DIGINEST")
        hr.font.name = "Calibri"
        hr.font.size = Pt(7.5)
        hr.font.color.rgb = MUTED

        ftr = section.footer
        fp = ftr.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fr1 = fp.add_run("DigiNest  ·  Commercial Edition  ·  Not Legal Advice    |    Page ")
        fr1.font.name = "Calibri"
        fr1.font.size = Pt(7.5)
        fr1.font.color.rgb = MUTED
        fr_pg = fp.add_run()
        fr_pg.font.name = "Calibri"
        fr_pg.font.size = Pt(7.5)
        fr_pg.font.color.rgb = MUTED
        add_page_number_field(fr_pg)

    # Normal style
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = INK

    # Cover Page
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(72)
    r = p.add_run("DIGINEST   ·   CLIENT COMMUNICATION SERIES")
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.bold = True
    r.font.color.rgb = GOLD

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(42)
    r = p.add_run("The Wedding\nPhotographer’s")
    r.font.name = "Georgia"
    r.font.size = Pt(32)
    r.font.bold = True
    r.font.color.rgb = INK

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run("Difficult Conversations Kit")
    r.font.name = "Georgia"
    r.font.size = Pt(28)
    r.font.italic = True
    r.font.color.rgb = GOLD

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(18)
    r = p.add_run(PRODUCT_META["subtitle"])
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.color.rgb = ESPRESSO

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(36)
    r = p.add_run("15 CATEGORIES   ·   53 TEMPLATES   ·   QUICK-START GUIDE")
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.bold = True
    r.font.color.rgb = INK

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run("Editable DOCX Edition  ·  Matches the PDF Edition 100%")
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(120)
    r = p.add_run(f"COMMERCIAL EDITION  ·  VERSION {PRODUCT_META['version']}  ·  {PRODUCT_META['year']}")
    r.font.name = "Calibri"
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = GOLD

    doc.add_page_break()

    # Table of Contents
    p = doc.add_paragraph()
    r = p.add_run("NAVIGATION")
    r.font.size = Pt(8)
    r.font.bold = True
    r.font.color.rgb = GOLD
    p = doc.add_paragraph()
    r = p.add_run("Table of Contents")
    r.font.name = "Georgia"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = INK

    toc_tbl = doc.add_table(rows=0, cols=2)
    toc_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    toc_entries = [("Quick-Start Guide & Disclaimer", "Front Matter")]
    for cat in ALL_CATEGORIES:
        toc_entries.append((
            f"{cat['id']:02d}. {cat['name']}",
            f"Templates {cat['templates'][0]['num']}–{cat['templates'][-1]['num']} ({len(cat['templates'])})"
        ))
    toc_entries.append(("Quick-Reference Index by Situation", "Templates 01–53"))

    for left_txt, right_txt in toc_entries:
        row = toc_tbl.add_row()
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(4.8)
        c1.width = Inches(2.2)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(left_txt)
        r0.font.size = Pt(9.5)
        r0.font.bold = True
        r0.font.color.rgb = INK
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = p1.add_run(right_txt)
        r1.font.size = Pt(8.8)
        r1.font.color.rgb = MUTED
        for c in (c0, c1):
            set_cell_borders(c, bottom=("single", 4, HEX_STONE))
            set_cell_margins(c, top=75, bottom=75, left=60, right=60)

    doc.add_page_break()

    # Quick-Start Guide
    p = doc.add_paragraph()
    r = p.add_run("GETTING STARTED")
    r.font.size = Pt(8)
    r.font.bold = True
    r.font.color.rgb = GOLD
    p = doc.add_paragraph()
    r = p.add_run("Quick-Start Guide")
    r.font.name = "Georgia"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = INK

    for sec in QUICK_START_SECTIONS:
        hp = doc.add_paragraph()
        hp.paragraph_format.space_before = Pt(10)
        hp.paragraph_format.space_after = Pt(3)
        hr = hp.add_run(sec["title"])
        hr.font.name = "Georgia"
        hr.font.size = Pt(12.5)
        hr.font.bold = True
        hr.font.color.rgb = INK
        for para in sec.get("paragraphs", []):
            bp = doc.add_paragraph(para)
            bp.paragraph_format.space_after = Pt(4)
        for b in sec.get("bullets", []):
            bp = doc.add_paragraph(f"•  {b}")
            bp.paragraph_format.left_indent = Inches(0.22)
            bp.paragraph_format.space_after = Pt(2.5)

    doc.add_paragraph()
    dt = doc.add_table(rows=1, cols=1)
    dc = dt.cell(0, 0)
    set_cell_shading(dc, HEX_LINEN_ALT)
    set_cell_borders(dc, left=("single", 18, HEX_ESPRESSO), top=("single", 4, HEX_STONE),
                     right=("single", 4, HEX_STONE), bottom=("single", 4, HEX_STONE))
    set_cell_margins(dc, top=110, bottom=110, left=160, right=160)
    dp = dc.paragraphs[0]
    dr1 = dp.add_run("IMPORTANT DISCLAIMER\n")
    dr1.font.bold = True
    dr1.font.size = Pt(8.5)
    dr1.font.color.rgb = ESPRESSO
    dr2 = dp.add_run(DISCLAIMER_TEXT)
    dr2.font.size = Pt(8.3)
    dr2.font.color.rgb = ESPRESSO

    # Categories & 53 Templates
    for cat in ALL_CATEGORIES:
        doc.add_page_break()
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(14)
        cr = cp.add_run(f"CATEGORY {cat['id']:02d} OF {len(ALL_CATEGORIES)}")
        cr.font.size = Pt(8.5)
        cr.font.bold = True
        cr.font.color.rgb = GOLD

        ct = doc.add_paragraph()
        ct.alignment = WD_ALIGN_PARAGRAPH.CENTER
        ct.paragraph_format.space_after = Pt(4)
        ctr = ct.add_run(cat["name"])
        ctr.font.name = "Georgia"
        ctr.font.size = Pt(22)
        ctr.font.bold = True
        ctr.font.color.rgb = INK

        cd = doc.add_paragraph()
        cd.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cd.paragraph_format.space_after = Pt(14)
        cdr = cd.add_run(cat["description"])
        cdr.font.size = Pt(10)
        cdr.font.italic = True
        cdr.font.color.rgb = MUTED

        for t in cat["templates"]:
            tp = doc.add_paragraph()
            tp.paragraph_format.space_before = Pt(8)
            tp.paragraph_format.space_after = Pt(1)
            tp.paragraph_format.keep_with_next = True
            tr = tp.add_run(f"TEMPLATE {t['num']}")
            tr.font.size = Pt(8)
            tr.font.bold = True
            tr.font.color.rgb = GOLD

            tt = doc.add_paragraph()
            tt.paragraph_format.space_after = Pt(3)
            tt.paragraph_format.keep_with_next = True
            ttr = tt.add_run(t["title"])
            ttr.font.name = "Georgia"
            ttr.font.size = Pt(13)
            ttr.font.bold = True
            ttr.font.color.rgb = INK

            # Metadata box
            mt = doc.add_table(rows=1, cols=1)
            mc = mt.cell(0, 0)
            set_cell_shading(mc, HEX_LINEN)
            set_cell_borders(mc, left=("single", 4, HEX_STONE), top=("single", 4, HEX_STONE),
                             right=("single", 4, HEX_STONE), bottom=("single", 4, HEX_STONE))
            set_cell_margins(mc, top=75, bottom=75, left=130, right=130)
            mp = mc.paragraphs[0]
            mp.paragraph_format.space_after = Pt(0)
            for label, val, nl in [
                ("Situation: ", t["situation"], "\n"),
                ("When to use: ", t["when_to_use"], "\n"),
                ("Subject line: ", t["subject"], ""),
            ]:
                rl = mp.add_run(label)
                rl.font.bold = True
                rl.font.size = Pt(8.5)
                rl.font.color.rgb = ESPRESSO
                rv = mp.add_run(val + nl)
                rv.font.size = Pt(8.5)
                rv.font.color.rgb = ESPRESSO

            # Spacer
            sp = doc.add_paragraph()
            sp.paragraph_format.space_before = Pt(2)
            sp.paragraph_format.space_after = Pt(2)

            # Message box
            bt = doc.add_table(rows=1, cols=1)
            bc = bt.cell(0, 0)
            set_cell_borders(bc, left=("single", 16, HEX_GOLD), top=("single", 4, HEX_STONE),
                             right=("single", 4, HEX_STONE), bottom=("single", 4, HEX_STONE))
            set_cell_margins(bc, top=100, bottom=100, left=150, right=150)
            bp = bc.paragraphs[0]
            bp.paragraph_format.space_after = Pt(0)
            br = bp.add_run(t["body"])
            br.font.size = Pt(9.1)
            br.font.color.rgb = INK

            if t.get("alt_label") and t.get("alt_body"):
                sp2 = doc.add_paragraph()
                sp2.paragraph_format.space_before = Pt(1.5)
                sp2.paragraph_format.space_after = Pt(1.5)
                at = doc.add_table(rows=1, cols=1)
                ac = at.cell(0, 0)
                set_cell_shading(ac, HEX_LINEN_ALT)
                set_cell_borders(ac, left=("single", 12, HEX_ESPRESSO))
                set_cell_margins(ac, top=70, bottom=70, left=140, right=140)
                ap = ac.paragraphs[0]
                ap.paragraph_format.space_after = Pt(0)
                ar1 = ap.add_run(f"{t['alt_label']}: ")
                ar1.font.bold = True
                ar1.font.size = Pt(8.6)
                ar1.font.color.rgb = ESPRESSO
                ar2 = ap.add_run(t["alt_body"])
                ar2.font.size = Pt(8.6)
                ar2.font.color.rgb = ESPRESSO

            np = doc.add_paragraph()
            np.paragraph_format.space_before = Pt(3)
            np.paragraph_format.space_after = Pt(10)
            nr1 = np.add_run("Customization Note: ")
            nr1.font.bold = True
            nr1.font.italic = True
            nr1.font.size = Pt(8.2)
            nr1.font.color.rgb = MUTED
            nr2 = np.add_run(t["note"])
            nr2.font.italic = True
            nr2.font.size = Pt(8.2)
            nr2.font.color.rgb = MUTED

    # Quick-Reference Index
    doc.add_page_break()
    p = doc.add_paragraph()
    r = p.add_run("AT A GLANCE")
    r.font.size = Pt(8)
    r.font.bold = True
    r.font.color.rgb = GOLD
    p = doc.add_paragraph()
    r = p.add_run("Quick-Reference Index by Situation")
    r.font.name = "Georgia"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = INK

    idx_tbl = doc.add_table(rows=1, cols=3)
    idx_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = idx_tbl.rows[0].cells
    for i, label in enumerate(["#", "Situation / Template Title", "Category"]):
        set_cell_shading(hdr_cells[i], HEX_INK)
        set_cell_margins(hdr_cells[i], top=60, bottom=60, left=80, right=80)
        hp = hdr_cells[i].paragraphs[0]
        hr = hp.add_run(label)
        hr.font.bold = True
        hr.font.size = Pt(8.2)
        hr.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for idx_i, (cat, t) in enumerate(get_all_templates()):
        row = idx_tbl.add_row()
        bg = HEX_LINEN if idx_i % 2 == 1 else "FFFFFF"
        for i, val in enumerate([t["num"], t["title"], cat["name"]]):
            c = row.cells[i]
            set_cell_shading(c, bg)
            set_cell_borders(c, bottom=("single", 2, HEX_STONE))
            set_cell_margins(c, top=48, bottom=48, left=80, right=80)
            cp = c.paragraphs[0]
            cp.paragraph_format.space_after = Pt(0)
            cr = cp.add_run(val)
            cr.font.size = Pt(8.0)
            cr.font.bold = (i == 0)
            cr.font.color.rgb = INK

    out_path = os.path.join(PRODUCT_DIR, "Wedding-Photographers-Difficult-Conversations-Kit.docx")
    doc.save(out_path)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    build_docx()
