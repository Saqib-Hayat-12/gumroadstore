# -*- coding: utf-8 -*-
"""Build FINAL_BOOK.docx and FINAL_BOOK.pdf from manuscript.md.

DOCX: professionally styled interior with a visible static Contents page of
      clickable internal links (bookmarks _toc_01.._toc_18), no field codes,
      no "Update Field" placeholder.
PDF:  6x9 trade trim via reportlab, accurate Table of Contents, headers/footers.
"""
import os, re
from lib import PALETTE, META, parse_markdown, count_words, inline_parts

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BUILD = os.path.join(ROOT, "build")
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(BUILD, "manuscript.md"), encoding="utf-8") as f:
    TEXT = f.read()
BLOCKS = parse_markdown(TEXT)
WORD_COUNT = count_words(BLOCKS)
print("Parsed blocks:", len(BLOCKS), "| approx words:", WORD_COUNT)

GREEN = "1F3A2E"
GREEN_DARK = "142820"
RED = "A32626"
INK = "262826"
MUTED = "6E6E66"
STONE = "DFD8CE"
IVORY = "FAF7F0"

def pdf_markup(text):
    """Convert **bold** and *italic* to reportlab markup."""
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    parts = re.split(r'(\*\*.+?\*\*)', text)
    out = []
    for p in parts:
        if len(p) > 4 and p.startswith('**') and p.endswith('**'):
            inner = p[2:-2]
            # allow italics inside bold
            out.append('<b>' + re.sub(r'\*(.+?)\*', r'<i>\1</i>', inner) + '</b>')
        else:
            out.append(re.sub(r'\*(.+?)\*', r'<i>\1</i>', p))
    return ''.join(out)

# ===========================================================================
# DOCX
# ===========================================================================
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import docx.oxml.ns as ns

GREEN_RGB = RGBColor(0x1F, 0x3A, 0x2E)
RED_RGB = RGBColor(0xA3, 0x26, 0x26)
INK_RGB = RGBColor(0x26, 0x28, 0x26)
MUTED_RGB = RGBColor(0x6E, 0x6E, 0x66)
STONE_RGB = RGBColor(0xDF, 0xD8, 0xCE)
IVORY_RGB = RGBColor(0xFA, 0xF7, 0xF0)

def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def add_runs(par, text):
    for kind, content in inline_parts(text):
        r = par.add_run(content)
        if kind == 'bold':
            r.bold = True
        elif kind == 'italic':
            r.italic = True

def docx_hr(par):
    p = par._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), RED)
    pBdr.append(bottom)
    pPr.append(pBdr)

def add_bookmark(paragraph, name, bid):
    """Insert a named bookmark (unique id) into a paragraph."""
    start = OxmlElement('w:bookmarkStart')
    start.set(qn('w:id'), str(bid))
    start.set(qn('w:name'), name)
    end = OxmlElement('w:bookmarkEnd')
    end.set(qn('w:id'), str(bid))
    p = paragraph._p
    first = None
    for child in p.iterchildren():
        if child.tag != qn('w:pPr'):
            first = child
            break
    if first is not None:
        first.addprevious(start)
    else:
        p.append(start)
    p.append(end)

def add_hyperlink(paragraph, anchor, text, color, size, bold=False, underline=True, font_name='Georgia'):
    """Insert a clickable internal hyperlink anchored to a bookmark."""
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('w:anchor'), anchor)
    run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rFonts.set(qn('w:cs'), font_name)
    rPr.append(rFonts)
    if bold:
        rPr.append(OxmlElement('w:b'))
    rColor = OxmlElement('w:color'); rColor.set(qn('w:val'), color)
    rPr.append(rColor)
    rSz = OxmlElement('w:sz'); rSz.set(qn('w:val'), str(int(size * 2)))
    rPr.append(rSz)
    if underline:
        u = OxmlElement('w:u'); u.set(qn('w:val'), 'single')
        rPr.append(u)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    run.append(rPr)
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)

def add_clickable_toc(doc, names):
    """Insert a static Contents page with clickable links to each heading bookmark."""
    for i, title in enumerate(names):
        para = doc.add_paragraph()
        para.paragraph_format.space_after = Pt(7)
        para.paragraph_format.line_spacing = 1.2
        add_hyperlink(para, "_toc_%02d" % (i + 1), title, "1F3A2E", 12.5,
                      bold=False, underline=True)

def set_keep_with_next(paragraph):
    paragraph.paragraph_format.keep_with_next = True

def style_heading(doc, style_name, size, color, bold=True, font_name='Georgia', space_before=0, space_after=8, alignment=None):
    style = doc.styles[style_name]
    style.font.name = font_name
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = color
    style.paragraph_format.space_before = Pt(space_before)
    style.paragraph_format.space_after = Pt(space_after)
    if alignment is not None:
        style.paragraph_format.alignment = alignment
    # ensure east-asian font also matches
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.get_or_add_rFonts()
    rfonts.set(qn('w:ascii'), font_name)
    rfonts.set(qn('w:hAnsi'), font_name)
    rfonts.set(qn('w:eastAsia'), font_name)
    rfonts.set(qn('w:cs'), font_name)

def set_heading_outline(doc, style_name, level):
    style = doc.styles[style_name]
    pPr = style.element.get_or_add_pPr()
    ol = OxmlElement('w:outlineLvl')
    ol.set(qn('w:val'), str(level))
    pPr.append(ol)

def build_docx(path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(6); sec.page_height = Inches(9)
    sec.top_margin = Inches(0.85); sec.bottom_margin = Inches(0.85)
    sec.left_margin = Inches(0.75); sec.right_margin = Inches(0.75)
    # header/footer
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    hr = hp.add_run(META['title'].upper())
    hr.font.name = 'Georgia'; hr.font.size = Pt(7.5); hr.font.color.rgb = MUTED_RGB
    hr.bold = True
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run("Page ")
    fr.font.name = 'Georgia'; fr.font.size = Pt(8); fr.font.color.rgb = MUTED_RGB
    # page number field
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'PAGE \\* MERGEFORMAT')
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rFonts = OxmlElement('w:rFonts'); rFonts.set(qn('w:ascii'), 'Georgia'); rFonts.set(qn('w:hAnsi'), 'Georgia')
    rSz = OxmlElement('w:sz'); rSz.set(qn('w:val'), '16')
    color = OxmlElement('w:color'); color.set(qn('w:val'), MUTED)
    rPr.append(rFonts); rPr.append(rSz); rPr.append(color)
    t = OxmlElement('w:t'); t.text = '1'
    r.append(rPr); r.append(t)
    fld.append(r)
    fp._p.append(fld)

    # ---- styles ----
    normal = doc.styles['Normal']
    normal.font.name = 'Georgia'
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK_RGB
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing = 1.18
    style_heading(doc, 'Title', 34, GREEN_RGB, bold=True, space_after=10)
    style_heading(doc, 'Heading 1', 20, GREEN_RGB, bold=True, space_before=0, space_after=10, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    style_heading(doc, 'Heading 2', 14.5, GREEN_RGB, bold=True, space_before=14, space_after=5)
    style_heading(doc, 'Heading 3', 12, INK_RGB, bold=True, space_before=10, space_after=4)
    set_heading_outline(doc, 'Heading 1', 0)
    set_heading_outline(doc, 'Heading 2', 1)
    set_heading_outline(doc, 'Heading 3', 2)
    for ls in ('List Bullet', 'List Number'):
        st = doc.styles[ls]
        st.font.name = 'Georgia'; st.font.size = Pt(10.5); st.font.color.rgb = INK_RGB
        st.paragraph_format.space_after = Pt(4)
        st.paragraph_format.line_spacing = 1.15

    # ---- Title page ----
    for _ in range(5): doc.add_paragraph()
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run(META['series_tag']); r.font.size = Pt(11); r.font.color.rgb = RED_RGB
    r.bold = True; r.font.name = 'Georgia'
    for _ in range(3): doc.add_paragraph()
    tt = doc.add_paragraph(style='Title'); tt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tt.add_run(META['title']); r.font.name = 'Georgia'
    st = doc.add_paragraph(); st.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = st.add_run(META['subtitle']); r.font.size = Pt(13); r.font.color.rgb = INK_RGB
    r.italic = True; r.font.name = 'Georgia'
    for _ in range(7): doc.add_paragraph()
    a = doc.add_paragraph(); a.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = a.add_run("by " + META['author']); r.font.size = Pt(13); r.font.color.rgb = INK_RGB
    r.font.name = 'Georgia'
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(META['publisher']); r.font.size = Pt(11); r.font.color.rgb = MUTED_RGB

    doc.add_page_break()

    # ---- Copyright page ----
    cp = doc.add_paragraph(); r = cp.add_run(META['title']); r.bold = True; r.font.name = 'Georgia'
    r.font.size = Pt(13); r.font.color.rgb = GREEN_RGB
    sub = doc.add_paragraph(); r = sub.add_run(META['subtitle']); r.italic = True; r.font.size = Pt(10.5)
    doc.add_paragraph()
    cr = doc.add_paragraph(); add_runs(cr, "Copyright © %s %s" % (META['year'], META['author']))
    cr.runs[0].bold = True
    doc.add_paragraph(
        "All rights reserved. No part of this book may be reproduced, stored in a retrieval "
        "system, or transmitted in any form or by any means—electronic, mechanical, photocopying, "
        "recording, or otherwise—without the prior written permission of the publisher, except "
        "for brief quotations in critical reviews or noncommercial articles.")
    doc.add_paragraph(
        "This book is an independent hosting guide. It is not affiliated with, endorsed by, or "
        "sponsored by the National Mah Jongg League (NMJL) or any other organization. It does not "
        "teach the rules of mahjong, does not reproduce the official NMJL card, and does not present "
        "any unofficial score sheet or hand list as an official standard. For the rules and the "
        "current legal hands, consult the current NMJL card and a dedicated learn-to-play resource.")
    doc.add_paragraph(
        "The names, trademarks, and game materials of others are the property of their respective "
        "owners and are referenced here for identification only.")
    doc.add_paragraph("Editorial and permissions inquiries may be directed to the publisher.")
    doc.add_paragraph()
    ed = doc.add_paragraph()
    add_runs(ed, "Version %s. Available on Amazon.com." % META['version'])
    ed.runs[0].italic = True
    doc.add_page_break()

    # ---- Contents (static, clickable, anchored to heading bookmarks) ----
    ch = doc.add_paragraph(); r = ch.add_run("Contents"); r.bold = True; r.font.name = 'Georgia'
    r.font.size = Pt(20); r.font.color.rgb = GREEN_RGB
    doc.add_paragraph()
    chapter_titles = [payload for typ, payload in BLOCKS if typ == 'chapter']
    add_clickable_toc(doc, chapter_titles)
    doc.add_page_break()

    # ---- Body ----
    first_chapter_done = False
    for typ, payload in BLOCKS:
        if typ == 'chapter':
            if first_chapter_done:
                doc.add_page_break()
            first_chapter_done = True
            ch_index = chapter_titles.index(payload)
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(META['series_tag'])
            r.font.size = Pt(9); r.font.color.rgb = RED_RGB; r.bold = True; r.font.name = 'Georgia'
            h = doc.add_paragraph(style='Heading 1'); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            h.paragraph_format.keep_with_next = True
            r = h.add_run(payload); r.font.name = 'Georgia'
            add_bookmark(h, "_toc_%02d" % (ch_index + 1), ch_index + 1)
            hr = doc.add_paragraph(); docx_hr(hr); hr.alignment = WD_ALIGN_PARAGRAPH.CENTER
            hr.paragraph_format.space_after = Pt(18)
            doc.add_paragraph()
        elif typ == 'section':
            h = doc.add_paragraph(style='Heading 2'); h.paragraph_format.keep_with_next = True
            r = h.add_run(payload); r.font.name = 'Georgia'
        elif typ == 'subsection':
            h = doc.add_paragraph(style='Heading 3'); h.paragraph_format.keep_with_next = True
            r = h.add_run(payload); r.font.name = 'Georgia'
        elif typ == 'para':
            p = doc.add_paragraph(); add_runs(p, payload)
        elif typ == 'quote':
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.right_indent = Inches(0.3)
            p.paragraph_format.space_after = Pt(10)
            add_runs(p, "\u201C" + payload + "\u201D")
            for r in p.runs: r.italic = True; r.font.color.rgb = MUTED_RGB; r.font.name = 'Georgia'
        elif typ == 'bullet':
            p = doc.add_paragraph(style='List Bullet'); add_runs(p, payload)
        elif typ == 'number_list':
            for item_no, item_text in enumerate(payload, 1):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.22)
                p.paragraph_format.first_line_indent = Inches(-0.22)
                add_runs(p, str(item_no) + ". ")
                add_runs(p, item_text)
        elif typ == 'check':
            p = doc.add_paragraph(style='List Bullet')
            r = p.add_run("[   ]  "); r.font.name = 'Courier New'; r.font.color.rgb = RED_RGB; r.bold = True
            add_runs(p, payload)
        elif typ == 'rule':
            p = doc.add_paragraph(); docx_hr(p); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(10)
        elif typ == 'table':
            header, rows = payload
            tbl = doc.add_table(rows=1, cols=len(header))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl.autofit = False
            tbl.style = 'Table Grid'
            hdr = tbl.rows[0].cells
            for i, htext in enumerate(header):
                set_cell_bg(hdr[i], '1F3A2E')
                para = hdr[i].paragraphs[0]; para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.line_spacing = 1.1
                add_runs(para, htext)
                for run in para.runs:
                    run.font.color.rgb = IVORY_RGB; run.bold = True; run.font.size = Pt(8.5)
                    run.font.name = 'Georgia'
            for row in rows:
                cells = tbl.add_row().cells
                for i, ctext in enumerate(row):
                    para = cells[i].paragraphs[0]
                    para.paragraph_format.space_after = Pt(0)
                    para.paragraph_format.line_spacing = 1.1
                    add_runs(para, ctext)
                    for run in para.runs:
                        run.font.size = Pt(8.5); run.font.name = 'Georgia'
            doc.add_paragraph()

    # core properties
    cp = doc.core_properties
    cp.title = META['title']
    cp.subject = META['subtitle']
    cp.author = META['author']
    cp.last_modified_by = META['author']
    cp.category = "Crafts, Hobbies & Home"
    cp.comments = "Independent hosting guide; not affiliated with NMJL."
    cp.language = "en-US"

    doc.save(path)
    print("DOCX written:", path)

# ===========================================================================
# PDF (reportlab, 6x9 trade trim)
# ===========================================================================
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, ListFlowable, ListItem,
                                HRFlowable, PageBreak, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents

PAGE_W, PAGE_H = 6 * inch, 9 * inch
MARGIN = 0.75 * inch
FRAME_W = PAGE_W - 2 * MARGIN
C = {k: colors.HexColor(v) for k, v in PALETTE.items()}

body_style = ParagraphStyle('body', fontName='Times-Roman', fontSize=11, leading=16,
                              textColor=C['ink'], alignment=TA_JUSTIFY, spaceAfter=9)
styles = {
    'body': body_style,
    'chapter': ParagraphStyle('ChapterTitle', fontName='Times-Bold', fontSize=21,
                               leading=25, textColor=C['green'], alignment=TA_CENTER,
                               spaceBefore=6, spaceAfter=4, keepWithNext=True),
    'chapterkicker': ParagraphStyle('ChapterKicker', fontName='Helvetica-Bold', fontSize=9, leading=12,
                              textColor=C['red'], alignment=TA_CENTER, spaceAfter=2, keepWithNext=True),
    'section': ParagraphStyle('SectionTitle', fontName='Times-Bold', fontSize=14.5,
                              leading=18, textColor=C['green'], spaceBefore=14, spaceAfter=4,
                              keepWithNext=True),
    'subsection': ParagraphStyle('SubTitle', fontName='Times-Bold', fontSize=12,
                                  leading=15, textColor=C['ink'], spaceBefore=8, spaceAfter=3,
                                  keepWithNext=True),
    'quote': ParagraphStyle('quote', fontName='Times-Italic', fontSize=11, leading=16,
                             textColor=C['muted'], leftIndent=36, rightIndent=18, spaceAfter=10),
    # Compact list leading prevents a final one-item orphan while remaining readable.
    'bullet': ParagraphStyle('bullet', parent=body_style, leading=14, spaceAfter=1, alignment=TA_LEFT),
    'number': ParagraphStyle('number', parent=body_style, leading=14, spaceAfter=1, alignment=TA_LEFT),
    'check': ParagraphStyle('check', parent=body_style, spaceAfter=4, alignment=TA_LEFT,
                            leftIndent=14),
    'title': ParagraphStyle('title', fontName='Times-Bold', fontSize=32, leading=38,
                             textColor=C['green'], alignment=TA_CENTER),
    'subtitle': ParagraphStyle('subtitle', fontName='Times-Italic', fontSize=13, leading=17,
                                textColor=C['ink'], alignment=TA_CENTER),
    'toc1': ParagraphStyle('TOC1', fontName='Times-Bold', fontSize=11.5, leading=16,
                            textColor=C['ink'], spaceBefore=5),
    'toc2': ParagraphStyle('TOC2', fontName='Times-Roman', fontSize=9, leading=12.5,
                            textColor=C['muted'], leftIndent=16),
}

def make_table_flowable(header, rows):
    data = [[Paragraph(pdf_markup(h), ParagraphStyle('th', fontName='Helvetica-Bold',
              fontSize=8.5, leading=11, textColor=C['ivory'])) for h in header]]
    for row in rows:
        data.append([Paragraph(pdf_markup(c), ParagraphStyle('tc', fontName='Times-Roman',
                   fontSize=8.5, leading=11, textColor=C['ink'])) for c in row])
    t = Table(data, colWidths=[FRAME_W / len(header)] * len(header))
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), C['green']),
        ('GRID', (0, 0), (-1, -1), 0.5, C['stone']),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, C['ivory']]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t

class BookDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            sn = flowable.style.name
            if sn == 'ChapterTitle':
                self.notify('TOCEntry', (0, flowable.getPlainText(), self.page))

def on_page(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(C['stone']); canvas.setLineWidth(0.5)
        canvas.line(MARGIN, 0.6 * inch, PAGE_W - MARGIN, 0.6 * inch)
        canvas.setFont('Helvetica', 7.5); canvas.setFillColor(C['muted'])
        canvas.drawString(MARGIN, 0.45 * inch, META['title'].upper())
        canvas.drawRightString(PAGE_W - MARGIN, 0.45 * inch, "Page %d" % doc.page)
    canvas.restoreState()

def build_pdf(path):
    doc = BookDoc(path, pagesize=(PAGE_W, PAGE_H),
                  title=META['title'], author=META['author'],
                  subject=META['subtitle'],
                  creator=META['publisher'],
                  keywords="mahjong, hosting, party planning, American mahjong")
    doc.addPageTemplates([PageTemplate(id='all',
        frames=[Frame(MARGIN, MARGIN, FRAME_W, PAGE_H - 2 * MARGIN, id='main')],
        onPage=on_page)])

    s = []
    # Title page
    s.append(Spacer(1, 1.35 * inch))
    s.append(Paragraph(META['series_tag'], styles['chapterkicker']))
    s.append(Spacer(1, 0.28 * inch))
    s.append(Paragraph(META['title'], styles['title']))
    s.append(Spacer(1, 0.16 * inch))
    s.append(Paragraph(META['subtitle'], styles['subtitle']))
    s.append(Spacer(1, 1.35 * inch))
    s.append(Paragraph("by " + META['author'], ParagraphStyle('a', parent=styles['subtitle'],
                 fontSize=13, textColor=C['ink'])))
    s.append(Spacer(1, 0.1 * inch))
    s.append(Paragraph(META['publisher'], ParagraphStyle('p', parent=styles['subtitle'],
                 fontSize=11, textColor=C['muted'])))
    s.append(PageBreak())

    # Copyright
    s.append(Paragraph(META['title'], styles['subsection']))
    s.append(Paragraph(META['subtitle'], ParagraphStyle('cs', fontName='Times-Italic',
                 fontSize=10.5, textColor=C['ink'], spaceAfter=8)))
    s.append(Paragraph("<b>Copyright © %s %s</b>" % (META['year'], META['author']), styles['body']))
    s.append(Paragraph(
        "All rights reserved. No part of this book may be reproduced, stored in a retrieval "
        "system, or transmitted in any form or by any means—electronic, mechanical, "
        "photocopying, recording, or otherwise—without the prior written permission of the "
        "publisher, except for brief quotations in critical reviews or noncommercial articles.",
        styles['body']))
    s.append(Paragraph(
        "This book is an independent hosting guide. It is not affiliated with, endorsed by, or "
        "sponsored by the National Mah Jongg League (NMJL) or any other organization. It does not "
        "teach the rules of mahjong, does not reproduce the official NMJL card, and does not present "
        "any unofficial score sheet or hand list as an official standard. For the rules and the "
        "current legal hands, consult the current NMJL card and a dedicated learn-to-play resource.",
        styles['body']))
    s.append(Paragraph(
        "The names, trademarks, and game materials of others are the property of their respective "
        "owners and are referenced here for identification only.", styles['body']))
    s.append(Paragraph("Editorial and permissions inquiries may be directed to the publisher.",
                 styles['body']))
    s.append(Spacer(1, 6))
    s.append(Paragraph("Version %s. Available on Amazon.com." % META['version'],
                 ParagraphStyle('ed', parent=styles['body'], fontName='Times-Italic', spaceBefore=6)))
    s.append(PageBreak())

    # TOC
    s.append(Paragraph("Contents", ParagraphStyle('toc', parent=styles['chapter'], fontSize=20,
                                                   alignment=TA_CENTER)))
    s.append(Spacer(1, 6))
    toc = TableOfContents()
    toc.levelStyles = [styles['toc1']]
    toc.dotsMinLevel = 0
    toc.dotFillColor = C['stone']
    toc.dotsMinLevel = 0
    s.append(toc)
    s.append(PageBreak())

    # Body
    first_chapter_done = False
    for typ, payload in BLOCKS:
        if typ == 'chapter':
            if first_chapter_done:
                s.append(PageBreak())
            first_chapter_done = True
            blk = [Paragraph(META['series_tag'], styles['chapterkicker']),
                   Paragraph(payload, styles['chapter']),
                   HRFlowable(width="40%", thickness=1.2, color=C['red'], spaceAfter=16, hAlign='CENTER')]
            s.append(KeepTogether(blk))
            s.append(Spacer(1, 8))
        elif typ == 'section':
            s.append(Paragraph(payload, styles['section']))
        elif typ == 'subsection':
            s.append(Paragraph(payload, styles['subsection']))
        elif typ == 'para':
            s.append(Paragraph(pdf_markup(payload), styles['body']))
        elif typ == 'quote':
            s.append(Paragraph("\u201C" + pdf_markup(payload) + "\u201D", styles['quote']))
        elif typ == 'bullet':
            s.append(ListFlowable([ListItem(Paragraph(pdf_markup(payload), styles['bullet']),
                      leftIndent=14)], bulletType='bullet', bulletColor=C['green'],
                      start='circle', leftIndent=16))
        elif typ == 'number_list':
            items = [ListItem(Paragraph(pdf_markup(item_text), styles['number']), leftIndent=14)
                     for item_text in payload]
            s.append(ListFlowable(items, bulletType='1', leftIndent=18))
        elif typ == 'check':
            s.append(Paragraph("<b>[   ]</b>&nbsp;&nbsp;" + pdf_markup(payload), styles['check']))
        elif typ == 'rule':
            s.append(HRFlowable(width="50%", thickness=0.6, color=C['stone'],
                      spaceBefore=4, spaceAfter=8, hAlign='CENTER'))
        elif typ == 'table':
            s.append(make_table_flowable(*payload))
            s.append(Spacer(1, 8))

    doc.multiBuild(s)
    print("PDF written:", path, "| pages:", doc.page)

if __name__ == "__main__":
    build_pdf(os.path.join(OUT, "FINAL_BOOK.pdf"))
    build_docx(os.path.join(OUT, "FINAL_BOOK.docx"))

# Finalization QA trigger: list spacing and pre-publication copy are reviewed.

# CI rebuild trigger after dynamic wrap-width validation update.
