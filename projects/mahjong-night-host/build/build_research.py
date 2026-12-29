#!/usr/bin/env python3
"""Generate SOURCES_AND_COMPETITOR_ANALYSIS.xlsx and MARKET_RESEARCH_REPORT.pdf."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, HRFlowable)
from reportlab.lib.colors import HexColor

from lib import PALETTE, META

C = {k: HexColor(v) for k, v in PALETTE.items()}
OUT = "/home/user/gumroadstore/output"

# ---------------------------------------------------------------------------
# Data (verified figures only; estimates labeled)
# ---------------------------------------------------------------------------
COMPETITORS = [
    # title, author, pub, price, pages, rating, reviews, positioning, overlap, gap
    ["Mahjong for Beginners: Learn American Mahjong, Host a Night worth Repeating and start winning!",
     "Jade Shen", "Aug 19, 2026", "~$9.91 (list)", "88", "4.3", "22",
     "Rules + hosting + winning strategy",
     "Hosting + rules overlap; 'start winning' angle",
     "Centers winning, not hosting execution; no printable bundle"],
    ["The Mahjong Club: Game-Night Rituals, Cozy Table Ideas, Snacks, Style, and Social Traditions",
     "Daniel Chen", "Jun 2, 2026", "$12.99 (paperback)", "106", "5.0", "1",
     "Game-night rituals, cozy table ideas, snacks, style",
     "Closest hosting competitor; rituals/snacks/style",
     "Inspirational, not an execution system; no timeline/scripts/worksheets"],
    ["Get Your Mahj On",
     "Kate LaGere & Annie O'Grady (The Mahjong Line founders)", "Apr 6, 2027 (pre-order)",
     "$17.50 (hardcover)", "~160", "n/a (pre-order)", "n/a",
     "Culture / entertaining / brand lifestyle",
     "Entertaining + culture; brand-driven",
     "Lifestyle/culture, not a practical hosting system; hardcover price"],
    ["Mahjong: House Rules from Across the Asian Diaspora",
     "Nicole Wong", "Apr 8, 2025", "see listing", "176", "4.8", "see listing",
     "Diaspora house rules + host-a-party section",
     "Includes a host-a-party section",
     "Diaspora/rules focus, not American hosting execution"],
    ["Mahjong Made Easy",
     "Mahjong MeetUps", "May 10, 2024", "see listing", "28", "see listing", "see listing",
     "Thin beginner rules booklet",
     "Beginner rules",
     "Very thin (28 pp); not a hosting guide"],
    ["Rules-focused beginner books (Sandberg #1 Best Seller Gambling; Linda Moore; Noah Pierce; Egle Davidson)",
     "various", "various", "various", "various", "various", "various",
     "Rules instruction",
     "Teach the game",
     "Not hosting guides; different job-to-be-done"],
]

SOURCES = [
    ["AP News (Sep 6, 2025)", "Mahjong nights booming; Eventbrite reported 179% increase in U.S. mahjong events 2023→2024; YLL Mahjong Club SF up to 200 guests.",
     "Verified (reported figure)"],
    ["Bastillepost / Yelp (Aug 2025)", "Yelp 'mahjong club' searches +4,467% Sep 2024–Aug 2025; mahjong classes +819%.",
     "Verified (reported figure)"],
    ["USA Mahjong 'State of American Mahjong 2026'", "Eventbrite 179% events; Axios 94% more game nights YoY; 1,026 clubs nationwide (Texas 97, Florida 2nd); NMJL 89th card released Apr 1 2026 valid through Mar 31 2027; WSJ reported mahjong at summer camps 2026.",
     "Verified (reported figures)"],
    ["AAA Network / Yelp 2026 trend", "Mahjong named a top trend; Prof. Annelise Heinz (Univ. of Oregon) quoted on Gen Z analog appeal.",
     "Verified (reported)"],
    ["Amazon product page: The Mahjong Club (B0H3QBVTP7)", "$12.99 paperback, 106 pp, 5.0 stars (1 review), The Mahjong Library series; categories Puzzles & Games / Reference.",
     "Verified (fetched page)"],
    ["Amazon product page: Mahjong for Beginners, Jade Shen (B0HKMFQPF6)", "88 pp, list ~$9.91, 4.3 stars (22 reviews), pub Aug 19 2026, ISBN 979-8997333232.",
     "Verified (fetched page)"],
    ["Amazon product page: Get Your Mahj On (0063591464)", "$17.50 pre-order, Kate LaGere & Annie O'Grady (The Mahjong Line founders), Harvest, hardcover ~160 pp.",
     "Verified (fetched page)"],
    ["Etsy / printable marketplaces (observed listings)", "Paid Mahjong party printable bundles (AndersRuff $14.96–$29.95; 'How to Host Mahjong Night Printable Guide' CA$11.98; 'American Mahjong Host Planner' CA$11.50; 'Mahjong Table Guide Printable' $1.75).",
     "Verified (observed listings)"],
]

DIFFERENTIATORS = [
    ["1. Execution system, not inspiration",
     "A six-week timeline, exact invitation/coaching scripts, and a minute-by-minute evening schedule that take a host from first idea to a recurring night — not just ideas and mood.",
     "The Mahjong Club (rituals/style); Get Your Mahj On (culture/lifestyle)"],
    ["2. Free printable worksheet bundle",
     "10 companion worksheets (invitation, guest planning, shopping, table setup, timeline, beginner welcome sheet, food/drink, scorekeeping, post-event, recurring planner) included as a bonus PDF.",
     "Etsy sells these printables separately ($1.75–$29.95); no book competitor bundles them"],
    ["3. Beginner-comfort playbook",
     "A printable welcome sheet, helper-pairing method, and the precise coaching language that keeps new players confident — using the current NMJL card without teaching the full rules.",
     "Jade Shen (rules + winning); rules books (teach the game)"],
    ["4. Problem-solving + recurring-club operations",
     "Concrete fixes for slow players, disputes, late arrivals, mixed skill levels, and fizzled nights, plus how to grow a one-off into a tradition.",
     "All competitors are one-night or rules focused"],
    ["5. American-vs-other-variant clarity + sourcing",
     "Explicit guidance distinguishing American mahjong from other variants (rules/equipment/traditions) and where to source sets, cards, and learn-to-play books.",
     "Competitors assume the variant or focus on rules/diaspora"],
]

KEYWORDS = [
    ["mahjong night hosting guide american mahjong party planning", "Core noun + action + variant"],
    ["how to host mahjong night beginner friendly game night ideas", "How-to intent + beginner"],
    ["mahjong party planning checklist table setup entertaining guide", "Checklist/setup intent"],
    ["american mahjong for beginners hostess gift game night book", "Gift intent + variant"],
    ["mahjong club hosting tips food drinks seating scorekeeping", "Club/ops intent"],
    ["mahjong night ideas themes recurring game night planner", "Ideas + recurring intent"],
    ["host a mahjong party printable worksheets invitation template", "Printable/template intent"],
]

# ---------------------------------------------------------------------------
# XLSX
# ---------------------------------------------------------------------------
def build_xlsx():
    wb = Workbook()
    hdr_fill = PatternFill("solid", fgColor="1F3A2E")
    hdr_font = Font(bold=True, color="FAF7F0", size=10)
    thin = Side(style="thin", color="6E6E66")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    wrap = Alignment(wrap_text=True, vertical="top")

    def sheet(name, headers, rows, widths):
        ws = wb.create_sheet(name)
        ws.append(headers)
        for c in ws[1]:
            c.fill = hdr_fill; c.font = hdr_font; c.alignment = wrap; c.border = border
        for r in rows:
            ws.append(r)
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
            for c in row:
                c.alignment = wrap; c.border = border
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        ws.freeze_panes = "A2"
        return ws

    wb.remove(wb.active)
    sheet("Competitors",
          ["Title", "Author", "Pub date", "Price", "Pages", "Rating", "Reviews",
           "Positioning", "Overlap with us", "Gap / our opening"],
          COMPETITORS, [42, 26, 16, 16, 8, 8, 10, 30, 30, 34])
    sheet("Sources",
          ["Source", "Key figures / findings", "Status"],
          SOURCES, [40, 90, 22])
    sheet("Differentiators",
          ["Differentiator", "What we do", "Competitor contrast"],
          DIFFERENTIATORS, [30, 70, 44])
    sheet("Keywords",
          ["Keyword phrase (KDP backend)", "Intent / rationale"],
          KEYWORDS, [60, 50])
    sheet("Notes",
          ["Item", "Detail"],
          [["Honesty rule", "Only verified figures are shown as facts. Estimates are labeled. No keyword volumes, sales, or rankings are claimed."],
           ["Variant", "Book is about American mahjong; it does not teach the complete game and does not reproduce the NMJL card."],
           ["Pricing", "Closest competitor $12.99 (106 pp). Suggested: $9.99 Kindle / $14.99 paperback."],
           ["Categories", "See KEYWORDS_AND_CATEGORIES.txt; confirm exact KDP nodes at upload."]],
          [22, 110])
    out = os.path.join(OUT, "SOURCES_AND_COMPETITOR_ANALYSIS.xlsx")
    wb.save(out)
    print("XLSX written:", out)

# ---------------------------------------------------------------------------
# PDF report
# ---------------------------------------------------------------------------
def build_pdf():
    PAGE_W, PAGE_H = LETTER
    MARGIN = 0.75 * inch

    def deco(canv, doc):
        canv.saveState()
        canv.setStrokeColor(C['green']); canv.setLineWidth(1.5)
        canv.line(MARGIN, PAGE_H - 0.55*inch, PAGE_W - MARGIN, PAGE_H - 0.55*inch)
        canv.setFont("Helvetica-Bold", 8); canv.setFillColor(C['green'])
        canv.drawString(MARGIN, PAGE_H - 0.45*inch, "THE MAHJONG NIGHT HOST")
        canv.setFont("Helvetica", 8); canv.setFillColor(C['muted'])
        canv.drawRightString(PAGE_W - MARGIN, PAGE_H - 0.45*inch, "Market Research Report")
        canv.setFont("Helvetica", 8)
        canv.drawCentredString(PAGE_W/2, 0.5*inch, f"Page {doc.page}")
        canv.restoreState()

    doc = BaseDocTemplate(os.path.join(OUT, "MARKET_RESEARCH_REPORT.pdf"), pagesize=LETTER,
                          leftMargin=MARGIN, rightMargin=MARGIN, topMargin=0.85*inch,
                          bottomMargin=0.7*inch, title="Market Research Report",
                          author=META['author'])
    frame = Frame(MARGIN, 0.7*inch, PAGE_W - 2*MARGIN, PAGE_H - 1.55*inch, id='main')
    doc.addPageTemplates([PageTemplate(id='main', frames=[frame], onPage=deco)])

    s_title = ParagraphStyle('t', fontName='Times-Bold', fontSize=22, leading=26,
                             textColor=C['green'], alignment=TA_CENTER, spaceAfter=4)
    s_sub = ParagraphStyle('sub', fontName='Times-Italic', fontSize=11, leading=14,
                           textColor=C['muted'], alignment=TA_CENTER, spaceAfter=10)
    s_h = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=12, leading=15,
                         textColor=C['green'], spaceBefore=14, spaceAfter=4)
    s_b = ParagraphStyle('b', fontName='Times-Roman', fontSize=11, leading=15,
                         textColor=C['ink'], spaceAfter=6)
    s_c = ParagraphStyle('c', fontName='Times-Roman', fontSize=9, leading=12,
                         textColor=C['ink'])

    story = [Paragraph("Market Research Report", s_title),
             Paragraph("The Mahjong Night Host — evidence, competitors, and differentiation", s_sub),
             HRFlowable(width="100%", thickness=1, color=C['red'], spaceAfter=10)]

    story.append(Paragraph("Verdict", s_h))
    story.append(Paragraph(
        "The topic <b>passes</b> market validation. Multiple independent, reported signals "
        "confirm a growing U.S. mahjong boom and an unmet need for a practical hosting guide. "
        "No keyword volumes, sales, or rankings are claimed; every figure below is a reported "
        "figure from a named source.", s_b))

    story.append(Paragraph("Verified market evidence", s_h))
    ev = [["Source", "Finding"],
          ["AP News (Sep 6, 2025)", "Eventbrite reported a 179% increase in U.S. mahjong events 2023→2024; YLL Mahjong Club (SF) up to 200 guests."],
          ["Bastillepost / Yelp (Aug 2025)", "Yelp 'mahjong club' searches +4,467% (Sep 2024–Aug 2025); mahjong classes +819%."],
          ["USA Mahjong, State of American Mahjong 2026", "1,026 U.S. clubs (Texas 97, Florida 2nd); Axios 94% more game nights YoY; NMJL 89th card released Apr 1 2026 (valid through Mar 31 2027); WSJ reported mahjong at summer camps 2026."],
          ["AAA Network / Yelp 2026", "Mahjong named a top trend; Prof. Annelise Heinz (Univ. of Oregon) on Gen Z analog appeal."],
          ["Etsy / printable marketplaces", "Paid mahjong party printable bundles sell for $1.75–$29.95 (AndersRuff, host planners, table guides) — proof of demand for host planning printables."]]
    t = Table([[Paragraph(f"<b>{c}</b>", ParagraphStyle('gh', parent=s_c, fontName='Helvetica-Bold', textColor=C['ivory'])) for c in ev[0]]] +
              [[Paragraph(c, s_c) for c in r] for r in ev[1:]],
              colWidths=[2.0*inch, 5.0*inch], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,0), C['green']),
                           ('GRID', (0,0), (-1,-1), 0.5, C['muted']),
                           ('ROWBACKGROUNDS', (0,1), (-1,-1), [C['ivory'], colors.white]),
                           ('VALIGN', (0,0), (-1,-1), 'TOP'),
                           ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
                           ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5)]))
    story.append(t)

    story.append(Paragraph("Competitor comparison", s_h))
    comp = [["Title (short)", "Price / pages", "Positioning", "Gap we exploit"],
            ["Mahjong for Beginners (Jade Shen)", "~$9.91 / 88 pp", "Rules + hosting + winning", "Winning-centered; no printables"],
            ["The Mahjong Club (Daniel Chen)", "$12.99 / 106 pp", "Rituals, cozy table, snacks, style", "Inspirational, not an execution system"],
            ["Get Your Mahj On (LaGere & O'Grady)", "$17.50 / ~160 pp (HC)", "Culture / entertaining / brand", "Lifestyle, not a hosting system"],
            ["Mahjong: House Rules (Nicole Wong)", "see listing / 176 pp", "Diaspora rules + host-a-party", "Rules/diaspora, not American hosting"],
            ["Mahjong Made Easy (Mahjong MeetUps)", "see listing / 28 pp", "Thin beginner rules", "Too thin; not hosting"],
            ["Rules-focused beginner books", "various", "Teach the game", "Different job-to-be-done"]]
    t2 = Table([[Paragraph(f"<b>{c}</b>", ParagraphStyle('gh2', parent=s_c, fontName='Helvetica-Bold', textColor=C['ivory'])) for c in comp[0]]] +
               [[Paragraph(c, s_c) for c in r] for r in comp[1:]],
               colWidths=[1.9*inch, 1.3*inch, 1.9*inch, 1.9*inch], repeatRows=1)
    t2.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,0), C['green']),
                            ('GRID', (0,0), (-1,-1), 0.5, C['muted']),
                            ('ROWBACKGROUNDS', (0,1), (-1,-1), [C['ivory'], colors.white]),
                            ('VALIGN', (0,0), (-1,-1), 'TOP'),
                            ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
                            ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5)]))
    story.append(t2)

    story.append(Paragraph("Five differentiators", s_h))
    for d in DIFFERENTIATORS:
        story.append(Paragraph(f"<b>{d[0]}.</b> {d[1]}", s_b))

    story.append(Paragraph("What remains uncertain", s_h))
    story.append(Paragraph(
        "Keyword search volumes were not verified (no tool used), so keyword choices are "
        "research-informed recommendations, not measured data. Sales and rankings for "
        "competitors were not available and are not claimed. KDP category paths must be "
        "confirmed in the browse tool at upload. The book's commercial performance cannot "
        "be predicted.", s_b))

    story.append(Paragraph("Method note", s_h))
    story.append(Paragraph(
        "Research used web search and fetched Amazon product pages. Figures are reported "
        "figures from named sources, presented as such. No evidence was invented.", s_b))

    doc.build(story)
    print("PDF report written:", os.path.join(OUT, "MARKET_RESEARCH_REPORT.pdf"))


if __name__ == "__main__":
    build_xlsx()
    build_pdf()
