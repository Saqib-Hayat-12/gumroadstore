# -*- coding: utf-8 -*-
"""Generate polished editorial PDF editions using ReportLab:
1. product/Wedding-Photographers-Difficult-Conversations-Kit.pdf
2. product/README.pdf
"""
import os
import sys
import html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import PRODUCT_META, DISCLAIMER_TEXT, QUICK_START_SECTIONS, ALL_CATEGORIES, get_all_templates

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT

# DigiNest Editorial Palette
INK = colors.HexColor("#1F2421")
ESPRESSO = colors.HexColor("#4A423B")
GOLD = colors.HexColor("#B08D57")
LINEN = colors.HexColor("#FAF8F5")
LINEN_ALT = colors.HexColor("#F4EFE8")
STONE = colors.HexColor("#DFD8CE")
MUTED = colors.HexColor("#6B655E")
WHITE = colors.white

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PRODUCT_DIR = os.path.join(ROOT, "product")
os.makedirs(PRODUCT_DIR, exist_ok=True)


def esc(text):
    return html.escape(text).replace("\n", "<br/>")


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        page_num = self._pageNumber
        width, height = letter
        if page_num == 1:
            # Cover page decoration
            self.saveState()
            # Full soft ivory background band on left accent
            self.setFillColor(INK)
            self.rect(0, 0, width, height, stroke=0, fill=1)
            # Subtle inner gold border frame
            self.setStrokeColor(GOLD)
            self.setLineWidth(1.0)
            self.rect(0.55 * inch, 0.55 * inch, width - 1.1 * inch, height - 1.1 * inch, stroke=1, fill=0)
            self.setStrokeColor(colors.HexColor("#5C4F3E"))
            self.setLineWidth(0.4)
            self.rect(0.65 * inch, 0.65 * inch, width - 1.3 * inch, height - 1.3 * inch, stroke=1, fill=0)
            # Text on cover
            self.setFillColor(GOLD)
            self.setFont("Helvetica-Bold", 10)
            self.drawCentredString(width / 2, height - 1.75 * inch, "D I G I N E S T   ·   C L I E N T   C O M M U N I C A T I O N   S E R I E S")

            self.setStrokeColor(GOLD)
            self.setLineWidth(0.8)
            self.line(width / 2 - 1.0 * inch, height - 2.0 * inch, width / 2 + 1.0 * inch, height - 2.0 * inch)

            self.setFillColor(WHITE)
            self.setFont("Times-Bold", 32)
            self.drawCentredString(width / 2, height - 3.35 * inch, "The Wedding")
            self.drawCentredString(width / 2, height - 3.88 * inch, "Photographer’s")
            self.setFillColor(GOLD)
            self.setFont("Times-Italic", 31)
            self.drawCentredString(width / 2, height - 4.45 * inch, "Difficult Conversations Kit")

            self.setFillColor(colors.HexColor("#E7E2DA"))
            self.setFont("Helvetica", 13)
            self.drawCentredString(width / 2, height - 5.25 * inch, PRODUCT_META["subtitle"])

            # Info pill row
            self.setStrokeColor(colors.HexColor("#6B5B44"))
            self.setLineWidth(0.7)
            box_w = 5.4 * inch
            box_h = 0.72 * inch
            bx = (width - box_w) / 2
            by = height - 6.75 * inch
            self.roundRect(bx, by, box_w, box_h, 4, stroke=1, fill=0)
            self.setFillColor(WHITE)
            self.setFont("Helvetica-Bold", 9)
            self.drawCentredString(width / 2, by + 0.42 * inch, "15 CATEGORIES    ·    53 TEMPLATES    ·    QUICK-START GUIDE")
            self.setFillColor(GOLD)
            self.setFont("Helvetica", 8.5)
            self.drawCentredString(width / 2, by + 0.19 * inch, "Warm & Firm Alternatives Included   |   PDF & Editable DOCX Edition")

            # Bottom brand footer
            self.setFillColor(colors.HexColor("#BFB7AC"))
            self.setFont("Helvetica", 9)
            self.drawCentredString(width / 2, 1.35 * inch, "Practical, calm, relationship-preserving templates for independent")
            self.drawCentredString(width / 2, 1.15 * inch, "wedding photographers and small photography studios.")

            self.setFillColor(GOLD)
            self.setFont("Helvetica-Bold", 8.5)
            self.drawCentredString(width / 2, 0.80 * inch, f"COMMERCIAL EDITION  ·  VERSION {PRODUCT_META['version']}  ·  {PRODUCT_META['year']}")
            self.restoreState()
            return

        # Standard running header & footer for pages 2+
        self.saveState()
        self.setStrokeColor(STONE)
        self.setLineWidth(0.6)
        self.line(0.65 * inch, height - 0.55 * inch, width - 0.65 * inch, height - 0.55 * inch)

        self.setFillColor(MUTED)
        self.setFont("Helvetica", 7.5)
        self.drawString(0.65 * inch, height - 0.47 * inch, "THE WEDDING PHOTOGRAPHER'S DIFFICULT CONVERSATIONS KIT")
        self.drawRightString(width - 0.65 * inch, height - 0.47 * inch, "DIGINEST")

        self.setStrokeColor(STONE)
        self.line(0.65 * inch, 0.55 * inch, width - 0.65 * inch, 0.55 * inch)
        self.setFillColor(MUTED)
        self.setFont("Helvetica", 7.5)
        self.drawString(0.65 * inch, 0.39 * inch, "DigiNest  ·  Commercial Communication Resource  ·  Not Legal Advice")
        self.drawRightString(width - 0.65 * inch, 0.39 * inch, f"Page {page_num} of {page_count}")
        self.restoreState()


def build_styles():
    styles = getSampleStyleSheet()
    return {
        "kicker": ParagraphStyle(
            "kicker", fontName="Helvetica-Bold", fontSize=8, leading=11,
            textColor=GOLD, spaceAfter=4, alignment=TA_LEFT
        ),
        "h1": ParagraphStyle(
            "h1", fontName="Times-Bold", fontSize=22, leading=26,
            textColor=INK, spaceAfter=8, spaceBefore=4
        ),
        "h2": ParagraphStyle(
            "h2", fontName="Times-Bold", fontSize=13.5, leading=17,
            textColor=INK, spaceBefore=10, spaceAfter=4
        ),
        "body": ParagraphStyle(
            "body", fontName="Helvetica", fontSize=9.3, leading=14,
            textColor=INK, spaceAfter=5
        ),
        "bullet": ParagraphStyle(
            "bullet", fontName="Helvetica", fontSize=9.2, leading=13.5,
            textColor=INK, leftIndent=14, firstLineIndent=-8, spaceAfter=3
        ),
        "muted": ParagraphStyle(
            "muted", fontName="Helvetica-Oblique", fontSize=8.3, leading=12,
            textColor=MUTED, spaceAfter=4
        ),
        "cat_num": ParagraphStyle(
            "cat_num", fontName="Helvetica-Bold", fontSize=9, leading=12,
            textColor=GOLD, alignment=TA_CENTER, spaceAfter=6
        ),
        "cat_title": ParagraphStyle(
            "cat_title", fontName="Times-Bold", fontSize=25, leading=30,
            textColor=INK, alignment=TA_CENTER, spaceAfter=8
        ),
        "cat_desc": ParagraphStyle(
            "cat_desc", fontName="Helvetica-Oblique", fontSize=10.5, leading=15,
            textColor=MUTED, alignment=TA_CENTER, spaceAfter=14
        ),
        "t_badge": ParagraphStyle(
            "t_badge", fontName="Helvetica-Bold", fontSize=7.8, leading=10,
            textColor=GOLD, spaceAfter=2
        ),
        "t_title": ParagraphStyle(
            "t_title", fontName="Times-Bold", fontSize=13.5, leading=16.5,
            textColor=INK, spaceAfter=4
        ),
        "meta": ParagraphStyle(
            "meta", fontName="Helvetica", fontSize=8.3, leading=11.8,
            textColor=ESPRESSO
        ),
        "msg": ParagraphStyle(
            "msg", fontName="Helvetica", fontSize=9.0, leading=13.4,
            textColor=INK
        ),
        "alt": ParagraphStyle(
            "alt", fontName="Helvetica", fontSize=8.6, leading=12.6,
            textColor=ESPRESSO
        ),
        "toc_cat": ParagraphStyle(
            "toc_cat", fontName="Helvetica-Bold", fontSize=9.2, leading=13,
            textColor=INK
        ),
        "toc_meta": ParagraphStyle(
            "toc_meta", fontName="Helvetica", fontSize=8.5, leading=13,
            textColor=MUTED, alignment=TA_RIGHT
        ),
        "idx_text": ParagraphStyle(
            "idx_text", fontName="Helvetica", fontSize=8.0, leading=10.6,
            textColor=INK
        ),
    }


def build_main_pdf():
    out_path = os.path.join(PRODUCT_DIR, "Wedding-Photographers-Difficult-Conversations-Kit.pdf")
    doc = SimpleDocTemplate(
        out_path,
        pagesize=letter,
        leftMargin=0.65 * inch,
        rightMargin=0.65 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.70 * inch,
        title=PRODUCT_META["title"],
        author=PRODUCT_META["brand"],
        subject=PRODUCT_META["subtitle"],
    )
    st = build_styles()
    content_w = letter[0] - 1.3 * inch
    story = []

    # Page 1 is drawn by NumberedCanvas cover hook
    story.append(Spacer(1, 1))
    story.append(PageBreak())

    # Page 2: Table of Contents
    story.append(Paragraph("NAVIGATION", st["kicker"]))
    story.append(Paragraph("Table of Contents", st["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=GOLD, spaceAfter=10))

    toc_rows = [
        [Paragraph("<b>Quick-Start Guide &amp; Disclaimer</b>", st["toc_cat"]),
         Paragraph("Front Matter", st["toc_meta"])]
    ]
    for cat in ALL_CATEGORIES:
        first_num = cat["templates"][0]["num"]
        last_num = cat["templates"][-1]["num"]
        toc_rows.append([
            Paragraph(f"<b>{cat['id']:02d}. {esc(cat['name'])}</b>", st["toc_cat"]),
            Paragraph(f"Templates {first_num}–{last_num}  ({len(cat['templates'])})", st["toc_meta"]),
        ])
    toc_rows.append([
        Paragraph("<b>Quick-Reference Index by Situation</b>", st["toc_cat"]),
        Paragraph("Templates 01–53", st["toc_meta"]),
    ])

    toc_table = Table(toc_rows, colWidths=[content_w * 0.70, content_w * 0.30])
    toc_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, STONE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.8, GOLD),
        ("TOPPADDING", (0, 0), (-1, -1), 6.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(toc_table)
    story.append(Spacer(1, 18))

    # Mini overview box on TOC page
    note_tbl = Table(
        [[Paragraph(
            "<b>About This Kit</b><br/>"
            "Every template in this guide solves a specific, real-world friction point in wedding photography. "
            "Use the category dividers to browse by topic, or flip straight to the Quick-Reference Index at the back "
            "to jump directly to the situation in front of you. Replace all <b>[bracketed placeholders]</b> and confirm "
            "any policy or clause references against your signed client agreement before sending.",
            st["meta"]
        )]],
        colWidths=[content_w]
    )
    note_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LINEN),
        ("LINEBEFORE", (0, 0), (0, -1), 3, GOLD),
        ("BOX", (0, 0), (-1, -1), 0.4, STONE),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(note_tbl)
    story.append(PageBreak())

    # Quick-Start Guide
    story.append(Paragraph("GETTING STARTED", st["kicker"]))
    story.append(Paragraph("Quick-Start Guide", st["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=GOLD, spaceAfter=8))

    for sec in QUICK_START_SECTIONS:
        story.append(Paragraph(esc(sec["title"]), st["h2"]))
        for p in sec.get("paragraphs", []):
            story.append(Paragraph(esc(p), st["body"]))
        for b in sec.get("bullets", []):
            story.append(Paragraph(f"•  {esc(b)}", st["bullet"]))

    story.append(Spacer(1, 14))
    disc_tbl = Table(
        [[Paragraph(f"<b>IMPORTANT DISCLAIMER</b><br/>{esc(DISCLAIMER_TEXT)}", st["meta"])]],
        colWidths=[content_w]
    )
    disc_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LINEN_ALT),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ESPRESSO),
        ("BOX", (0, 0), (-1, -1), 0.5, STONE),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(disc_tbl)

    # Categories & 53 Templates
    for cat in ALL_CATEGORIES:
        story.append(PageBreak())
        # Editorial Category Divider
        story.append(Spacer(1, 18))
        story.append(Paragraph(f"CATEGORY {cat['id']:02d} OF {len(ALL_CATEGORIES)}", st["cat_num"]))
        story.append(Paragraph(esc(cat["name"]), st["cat_title"]))
        story.append(HRFlowable(width="28%", thickness=1.2, color=GOLD, spaceAfter=10, hAlign="CENTER"))
        story.append(Paragraph(esc(cat["description"]), st["cat_desc"]))
        story.append(Spacer(1, 8))

        for t in cat["templates"]:
            block = []
            block.append(Paragraph(f"TEMPLATE {t['num']}", st["t_badge"]))
            block.append(Paragraph(esc(t["title"]), st["t_title"]))

            meta_html = (
                f"<b>Situation:</b> {esc(t['situation'])}<br/>"
                f"<b>When to use:</b> {esc(t['when_to_use'])}<br/>"
                f"<b>Subject line:</b> {esc(t['subject'])}"
            )
            meta_tbl = Table([[Paragraph(meta_html, st["meta"])]], colWidths=[content_w])
            meta_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), LINEN),
                ("BOX", (0, 0), (-1, -1), 0.4, STONE),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
            ]))
            block.append(meta_tbl)
            block.append(Spacer(1, 5))

            msg_tbl = Table([[Paragraph(esc(t["body"]), st["msg"])]], colWidths=[content_w])
            msg_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), WHITE),
                ("LINEBEFORE", (0, 0), (0, -1), 2.2, GOLD),
                ("BOX", (0, 0), (-1, -1), 0.4, STONE),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 11),
                ("RIGHTPADDING", (0, 0), (-1, -1), 11),
            ]))
            block.append(msg_tbl)

            if t.get("alt_label") and t.get("alt_body"):
                block.append(Spacer(1, 4))
                alt_tbl = Table(
                    [[Paragraph(f"<b>{esc(t['alt_label'])}:</b> {esc(t['alt_body'])}", st["alt"])]],
                    colWidths=[content_w]
                )
                alt_tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), LINEN_ALT),
                    ("LINEBEFORE", (0, 0), (0, -1), 2.0, ESPRESSO),
                    ("TOPPADDING", (0, 0), (-1, -1), 5.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 10),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ]))
                block.append(alt_tbl)

            block.append(Spacer(1, 3.5))
            block.append(Paragraph(f"<b>Customization Note:</b> {esc(t['note'])}", st["muted"]))
            block.append(Spacer(1, 14))

            story.append(KeepTogether(block))

    # Quick-Reference Index at the back
    story.append(PageBreak())
    story.append(Paragraph("AT A GLANCE", st["kicker"]))
    story.append(Paragraph("Quick-Reference Index by Situation", st["h1"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=GOLD, spaceAfter=8))

    idx_rows = [[
        Paragraph("<b>#</b>", st["idx_text"]),
        Paragraph("<b>Situation / Template Title</b>", st["idx_text"]),
        Paragraph("<b>Category</b>", st["idx_text"]),
    ]]
    for cat, t in get_all_templates():
        idx_rows.append([
            Paragraph(f"<b>{t['num']}</b>", st["idx_text"]),
            Paragraph(esc(t["title"]), st["idx_text"]),
            Paragraph(esc(cat["name"]), st["idx_text"]),
        ])
    idx_tbl = Table(idx_rows, colWidths=[0.42 * inch, content_w - 2.62 * inch, 2.20 * inch], repeatRows=1)
    idx_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LINEN]),
        ("LINEBELOW", (0, 0), (-1, -1), 0.25, STONE),
        ("TOPPADDING", (0, 0), (-1, -1), 3.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    # Make header text white explicitly
    idx_rows[0] = [
        Paragraph('<font color="#FFFFFF"><b>#</b></font>', st["idx_text"]),
        Paragraph('<font color="#FFFFFF"><b>Situation / Template Title</b></font>', st["idx_text"]),
        Paragraph('<font color="#FFFFFF"><b>Category</b></font>', st["idx_text"]),
    ]
    idx_tbl = Table(idx_rows, colWidths=[0.42 * inch, content_w - 2.62 * inch, 2.20 * inch], repeatRows=1)
    idx_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LINEN]),
        ("LINEBELOW", (0, 0), (-1, -1), 0.25, STONE),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(idx_tbl)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Wrote {out_path}")


def build_readme_pdf():
    out_path = os.path.join(PRODUCT_DIR, "README.pdf")
    doc = SimpleDocTemplate(
        out_path,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title=f"README — {PRODUCT_META['title']}",
        author=PRODUCT_META["brand"],
    )
    st = build_styles()
    content_w = letter[0] - 1.5 * inch
    story = [
        Paragraph("DIGINEST  ·  BUYER README &amp; USAGE GUIDE", st["kicker"]),
        Paragraph(esc(PRODUCT_META["title"]), st["h1"]),
        Paragraph(esc(PRODUCT_META["subtitle"]), st["muted"]),
        HRFlowable(width="100%", thickness=1.0, color=GOLD, spaceAfter=14),

        Paragraph("Thank You for Your Purchase!", st["h2"]),
        Paragraph(
            "Inside this digital download you have two complete, matching editions of all <b>53 ready-to-send "
            "client communication templates</b> across <b>15 real-world categories</b>:",
            st["body"]
        ),
        Paragraph("•  <b>Wedding-Photographers-Difficult-Conversations-Kit.pdf</b> — Polished, print-ready edition for quick reading and reference.", st["bullet"]),
        Paragraph("•  <b>Wedding-Photographers-Difficult-Conversations-Kit.docx</b> — Fully editable Word/Google Docs/Pages edition for fast customization and CRM pasting.", st["bullet"]),
        Paragraph("•  <b>README.pdf</b> — This quick orientation sheet.", st["bullet"]),

        Paragraph("Recommended 3-Step Workflow", st["h2"]),
        Paragraph("<b>1. Find your exact scenario</b> using the Table of Contents or the Quick-Reference Index at the back.", st["bullet"]),
        Paragraph("<b>2. Copy &amp; personalize</b> the message into Gmail, HoneyBook, Dubsado, Studio Ninja, or your preferred client portal. Replace every [bracketed placeholder] before sending.", st["bullet"]),
        Paragraph("<b>3. Check your contract &amp; pause if needed</b> — ensure every referenced policy, deadline, or clause matches your signed client agreement.", st["bullet"]),

        Paragraph("License &amp; Usage Rights", st["h2"]),
        Paragraph(
            "Your purchase grants you a single-business license to edit, customize, and use these templates in your own "
            "wedding photography business with clients. Please do not resell, redistribute, upload publicly, or share "
            "this kit as a standalone template product.",
            st["body"]
        ),
        Spacer(1, 14),
    ]
    disc_tbl = Table(
        [[Paragraph(f"<b>DISCLAIMER</b><br/>{esc(DISCLAIMER_TEXT)}", st["meta"])]],
        colWidths=[content_w]
    )
    disc_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LINEN),
        ("LINEBEFORE", (0, 0), (0, -1), 3, GOLD),
        ("BOX", (0, 0), (-1, -1), 0.4, STONE),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(disc_tbl)
    doc.build(story)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    build_main_pdf()
    build_readme_pdf()
