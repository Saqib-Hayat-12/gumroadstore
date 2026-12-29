# -*- coding: utf-8 -*-
"""Build FINAL_BOOK.docx and FINAL_BOOK.pdf from manuscript.md."""
import os, re
from lib import PALETTE, META, parse_markdown, count_words

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BUILD = os.path.join(ROOT, "build")
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(BUILD, "manuscript.md"), encoding="utf-8") as f:
    TEXT = f.read()
BLOCKS = parse_markdown(TEXT)
WORD_COUNT = count_words(BLOCKS)
print("Parsed blocks:", len(BLOCKS), "| approx words:", WORD_COUNT)

# ===========================================================================
# DOCX
# ===========================================================================
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

GREEN = RGBColor(0x1F, 0x3A, 0x2E)
RED = RGBColor(0xA3, 0x26, 0x26)
INK = RGBColor(0x26, 0x28, 0x26)
MUTED = RGBColor(0x6E, 0x6E, 0x66)
STONE = RGBColor(0xDF, 0xD8, 0xCE)
IVORY = RGBColor(0xFA, 0xF7, 0xF0)

def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def add_runs(par, text):
    parts = re.split(r'(\*\*.+?\*\*)', text)
    for p in parts:
        if len(p) > 4 and p.startswith('**') and p.endswith('**'):
            r = par.add_run(p[2:-2]); r.bold = True
        else:
            par.add_run(p)

def docx_hr(par):
    p = par._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), 'A32626')
    pBdr.append(bottom)
    pPr.append(pBdr)

def build_docx(path):
    doc = Document()
    # 6x9 trim, 0.75" margins
    sec = doc.sections[0]
    sec.page_width = Inches(6); sec.page_height = Inches(9)
    sec.top_margin = Inches(0.85); sec.bottom_margin = Inches(0.85)
    sec.left_margin = Inches(0.75); sec.right_margin = Inches(0.75)
    normal = doc.styles['Normal']
    normal.font.name = 'Calibri'; normal.font.size = Pt(11)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing = 1.15

    # ---- Title page ----
    for _ in range(4): doc.add_paragraph()
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run(META['series_tag']); r.font.size = Pt(11); r.font.color.rgb = RED
    r.bold = True; r.font.name = 'Georgia'
    for _ in range(2): doc.add_paragraph()
    tt = doc.add_paragraph(); tt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tt.add_run(META['title']); r.font.size = Pt(34); r.font.color.rgb = GREEN
    r.bold = True; r.font.name = 'Georgia'
    st = doc.add_paragraph(); st.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = st.add_run(META['subtitle']); r.font.size = Pt(13); r.font.color.rgb = INK
    r.italic = True; r.font.name = 'Georgia'
    for _ in range(6): doc.add_paragraph()
    a = doc.add_paragraph(); a.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = a.add_run("by " + META['author']); r.font.size = Pt(13); r.font.color.rgb = INK
    r.font.name = 'Georgia'
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(META['publisher']); r.font.size = Pt(11); r.font.color.rgb = MUTED

    doc.add_page_break()

    # ---- Copyright page ----
    cp = doc.add_paragraph(); r = cp.add_run(META['title']); r.bold = True; r.font.name='Georgia'
    r.font.size = Pt(13); r.font.color.rgb = GREEN
    sub = doc.add_paragraph(); r = sub.add_run(META['subtitle']); r.italic = True; r.font.size=Pt(10.5)
    doc.add_paragraph()
    cr = doc.add_paragraph(); add_runs(cr, "Copyright \u00A9 %s %s" % (META['year'], META['author']))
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
    add_runs(ed, "Version %s. Available as a Kindle ebook on Amazon.com." % META['version'])
    ed.runs[0].italic = True

    doc.add_page_break()

    # ---- Contents ----
    ch = doc.add_paragraph(); r = ch.add_run("Contents"); r.bold = True; r.font.name='Georgia'
    r.font.size = Pt(20); r.font.color.rgb = GREEN
    doc.add_paragraph()
    prev_level = None
    for typ, payload in BLOCKS:
        if typ == 'chapter':
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.0)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(payload); r.font.name='Georgia'; r.font.size=Pt(12); r.font.color.rgb=INK
            # page number placeholder line
            pg = doc.add_paragraph(); pg.paragraph_format.left_indent = Inches(0.25)
            pg.paragraph_format.space_after = Pt(4)
            rr = pg.add_run("............................................"); rr.font.color.rgb = STONE
            rr.font.size = Pt(9)
        elif typ in ('section',):
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(payload); r.font.name='Georgia'; r.font.size=Pt(10.5); r.font.color.rgb=MUTED
            r.italic = True
    doc.add_page_break()

    # ---- Body ----
    for typ, payload in BLOCKS:
        if typ == 'chapter':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(META['series_tag']); r.font.size=Pt(9); r.font.color.rgb=RED; r.bold=True
            r.font.name='Georgia'
            h = doc.add_paragraph(); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = h.add_run(payload); r.font.size=Pt(22); r.font.color.rgb=GREEN; r.bold=True
            r.font.name='Georgia'
            hr = doc.add_paragraph(); docx_hr(hr)
            hr.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()
        elif typ == 'section':
            h = doc.add_paragraph(); r = h.add_run(payload)
            r.font.size=Pt(15); r.font.color.rgb=GREEN; r.bold=True; r.font.name='Georgia'
            h.paragraph_format.space_before = Pt(10); h.paragraph_format.space_after = Pt(4)
        elif typ == 'subsection':
            h = doc.add_paragraph(); r = h.add_run(payload)
            r.font.size=Pt(12.5); r.font.color.rgb=INK; r.bold=True; r.font.name='Georgia'
            h.paragraph_format.space_before = Pt(6); h.paragraph_format.space_after = Pt(2)
        elif typ == 'para':
            p = doc.add_paragraph(); add_runs(p, payload)
        elif typ == 'quote':
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.right_indent = Inches(0.3)
            r = p.add_run("\u201C" + payload + "\u201D"); r.italic = True; r.font.color.rgb=MUTED
            r.font.name='Georgia'
        elif typ == 'bullet':
            p = doc.add_paragraph(style='List Bullet'); add_runs(p, payload)
        elif typ == 'number':
            p = doc.add_paragraph(style='List Number'); add_runs(p, payload)
        elif typ == 'check':
            p = doc.add_paragraph(style='List Bullet')
            r = p.add_run("[   ]  "); r.font.name='Courier New'; r.font.color.rgb=RED; r.bold=True
            add_runs(p, payload)
        elif typ == 'rule':
            p = doc.add_paragraph(); docx_hr(p); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        elif typ == 'table':
            header, rows = payload
            tbl = doc.add_table(rows=1, cols=len(header))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl.style = 'Table Grid'
            hdr = tbl.rows[0].cells
            for i, htext in enumerate(header):
                set_cell_bg(hdr[i], '1F3A2E')
                para = hdr[i].paragraphs[0]; add_runs(para, htext)
                for run in para.runs:
                    run.font.color.rgb = IVORY; run.bold = True; run.font.size = Pt(9.5)
            for row in rows:
                cells = tbl.add_row().cells
                for i, ctext in enumerate(row):
                    para = cells[i].paragraphs[0]; add_runs(para, ctext)
                    for run in para.runs:
                        run.font.size = Pt(9.5)
            doc.add_paragraph()

    doc.save(path)
    print("DOCX written:", path)

# ===========================================================================
# PDF (reportlab, 6x9 trade trim)
# ===========================================================================
from reportlab.lib.pagesizes import letter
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

def pdf_markup(text):
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    parts = re.split(r'(\*\*.+?\*\*)', text)
    out = []
    for p in parts:
        if len(p) > 4 and p.startswith('**') and p.endswith('**'):
            out.append('<b>' + p[2:-2] + '</b>')
        else:
            out.append(p)
    return ''.join(out)

body_style = ParagraphStyle('body', fontName='Times-Roman', fontSize=11, leading=15.5,
                              textColor=C['ink'], alignment=TA_JUSTIFY, spaceAfter=8)
styles = {
    'body': body_style,
    'chapter': ParagraphStyle('ChapterTitle', fontName='Times-Bold', fontSize=22,
                               leading=26, textColor=C['green'], alignment=TA_CENTER,
                               spaceBefore=6, spaceAfter=4),
    'section': ParagraphStyle('SectionTitle', fontName='Times-Bold', fontSize=14.5,
                              leading=18, textColor=C['green'], spaceBefore=10, spaceAfter=4),
    'subsection': ParagraphStyle('SubTitle', fontName='Times-Bold', fontSize=12,
                                  leading=15, textColor=C['ink'], spaceBefore=6, spaceAfter=2),
    'quote': ParagraphStyle('quote', fontName='Times-Italic', fontSize=11, leading=15,
                             textColor=C['muted'], leftIndent=36, rightIndent=18, spaceAfter=8),
    'kicker': ParagraphStyle('kicker', fontName='Helvetica-Bold', fontSize=9, leading=12,
                              textColor=C['red'], alignment=TA_CENTER, spaceAfter=4),
    'bullet': ParagraphStyle('bullet', parent=body_style, spaceAfter=4, alignment=TA_LEFT),
    'number': ParagraphStyle('number', parent=body_style, spaceAfter=4, alignment=TA_LEFT),
    'check': ParagraphStyle('check', parent=body_style, spaceAfter=4, alignment=TA_LEFT,
                            leftIndent=12),
    'title': ParagraphStyle('title', fontName='Times-Bold', fontSize=34, leading=40,
                             textColor=C['green'], alignment=TA_CENTER),
    'subtitle': ParagraphStyle('subtitle', fontName='Times-Italic', fontSize=13, leading=17,
                                textColor=C['ink'], alignment=TA_CENTER),
    'toc1': ParagraphStyle('TOC1', fontName='Times-Bold', fontSize=12, leading=18,
                            textColor=C['ink']),
    'toc2': ParagraphStyle('TOC2', fontName='Times-Roman', fontSize=10.5, leading=15,
                            textColor=C['muted'], leftIndent=14),
}

def make_table_flowable(header, rows):
    data = [[Paragraph(pdf_markup(h), ParagraphStyle('th', fontName='Helvetica-Bold',
              fontSize=9.5, leading=12, textColor=C['ivory'])) for h in header]]
    for row in rows:
        data.append([Paragraph(pdf_markup(c), ParagraphStyle('tc', fontName='Times-Roman',
                   fontSize=9.5, leading=12, textColor=C['ink'])) for c in row])
    t = Table(data, colWidths=[FRAME_W / len(header)] * len(header))
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), C['green']),
        ('GRID', (0, 0), (-1, -1), 0.5, C['stone']),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, C['ivory']]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t

class BookDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            sn = flowable.style.name
            if sn == 'ChapterTitle':
                self.notify('TOCEntry', (0, flowable.getPlainText(), self.page))
            elif sn == 'SectionTitle':
                self.notify('TOCEntry', (1, flowable.getPlainText(), self.page))

def on_page(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(C['stone']); canvas.setLineWidth(0.5)
        canvas.line(MARGIN, 0.6 * inch, PAGE_W - MARGIN, 0.6 * inch)
        canvas.setFont('Helvetica', 8); canvas.setFillColor(C['muted'])
        canvas.drawString(MARGIN, 0.45 * inch, META['title'])
        canvas.drawRightString(PAGE_W - MARGIN, 0.45 * inch, "Page %d" % doc.page)
    canvas.restoreState()

def build_pdf(path):
    doc = BookDoc(path, pagesize=(PAGE_W, PAGE_H))
    frame = Frame(MARGIN, MARGIN, FRAME_W, PAGE_H - 2 * MARGIN, id='main')
    doc.addPageTemplates([PageTemplate(id='all', frames=[frame], onPage=on_page)])

    s = []
    # Title page
    s.append(Spacer(1, 1.4 * inch))
    s.append(Paragraph(META['series_tag'], styles['kicker']))
    s.append(Spacer(1, 0.3 * inch))
    s.append(Paragraph(META['title'], styles['title']))
    s.append(Spacer(1, 0.18 * inch))
    s.append(Paragraph(META['subtitle'], styles['subtitle']))
    s.append(Spacer(1, 1.4 * inch))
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
    s.append(Paragraph("<b>Copyright \u00A9 %s %s</b>" % (META['year'], META['author']),
                 styles['body']))
    s.append(Paragraph(
        "All rights reserved. No part of this book may be reproduced, stored in a retrieval "
        "system, or transmitted in any form or by any means\u2014electronic, mechanical, "
        "photocopying, recording, or otherwise\u2014without the prior written permission of the "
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
    s.append(Paragraph("Version %s. Available as a Kindle ebook on Amazon.com." % META['version'],
                 ParagraphStyle('ed', parent=styles['body'], fontName='Times-Italic', spaceBefore=6)))
    s.append(PageBreak())

    # TOC
    s.append(Paragraph("Contents", ParagraphStyle('toc', parent=styles['chapter'], fontSize=20)))
    s.append(Spacer(1, 6))
    toc = TableOfContents()
    toc.levelStyles = [styles['toc1'], styles['toc2']]
    s.append(toc)
    s.append(PageBreak())

    # Body
    for typ, payload in BLOCKS:
        if typ == 'chapter':
            blk = [Paragraph(META['series_tag'], styles['kicker']),
                   Paragraph(payload, styles['chapter']),
                   HRFlowable(width="40%", thickness=1.2, color=C['red'], spaceAfter=10)]
            s.append(KeepTogether(blk))
            s.append(Spacer(1, 6))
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
        elif typ == 'number':
            s.append(ListFlowable([ListItem(Paragraph(pdf_markup(payload), styles['number']),
                      leftIndent=14)], bulletType='1', leftIndent=18))
        elif typ == 'check':
            s.append(Paragraph("<b>[   ]</b>&nbsp;&nbsp;" + pdf_markup(payload), styles['check']))
        elif typ == 'rule':
            s.append(HRFlowable(width="50%", thickness=0.6, color=C['stone'],
                      spaceBefore=4, spaceAfter=8, hAlign='CENTER'))
        elif typ == 'table':
            s.append(make_table_flowable(*payload))
            s.append(Spacer(1, 6))

    doc.multiBuild(s)
    print("PDF written:", path, "| pages:", doc.page)

if __name__ == "__main__":
    build_docx(os.path.join(OUT, "FINAL_BOOK.docx"))
    build_pdf(os.path.join(OUT, "FINAL_BOOK.pdf"))
