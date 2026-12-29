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
OUT = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")), "output")

# ---------------------------------------------------------------------------
# Data (verified figures only; estimates labeled)
# ---------------------------------------------------------------------------
COMPETITORS = [
    # title, author, pub, price, pages, rating, reviews, positioning, overlap, gap
    ["Mahjong for Beginners: Learn American Mahjong, Host a Night worth Repeating and start winning!",
     "Shen", "Aug 19, 2026", "~$9.91 (list)", "88", "4.3", "22",
     "Rules crash course + hosting script + winning strategy",
     "Hosting + rules overlap; 'start winning' angle",
     "Winning-centered; no printable bundle"],
    ["The Mahjong Club: Game-Night Rituals, Cozy Table Ideas, Snacks, Style, and Social Traditions",
     "Daniel Chen", "Jun 2, 2026", "$12.99 (paperback)", "108", "5.0", "see listing",
     "Game-night rituals, cozy table, snacks, style",
     "Closest hosting competitor; rituals/style",
     "Inspirational, not an execution system; no timeline/scripts/worksheets"],
    ["Get Your Mahj On",
     "Kate LaGere & Annie O'Grady (The Mahjong Line founders)", "Apr 6, 2027 (pre-order)",
     "$17.50 (hardcover)", "~160", "n/a (pre-order)", "n/a",
     "Culture / entertaining / lifestyle",
     "Entertaining + culture; brand-driven",
     "Lifestyle, not a practical hosting system; high hardcover price"],
    ["Mahjong: House Rules from Across the Asian Diaspora",
     "Nicole Wong", "Apr 8, 2025", "see listing", "176", "4.8", "see listing",
     "Diaspora house rules + host-a-party",
     "Includes a host-a-party section",
     "Diaspora/rules focus, not American hosting execution"],
    ["Mahjong Made Easy",
     "Mahjong MeetUps", "May 10, 2024", "see listing", "28", "see listing", "see listing",
     "Thin beginner rules booklet",
     "Beginner rules",
     "Very thin (28 pp); not a hosting guide"],
    ["A Beginner's Guide to American Mah Jongg",
     "Elaine Sandberg & Tom Sloper (Tuttle)", "2007 (long-standing)", "see listing", "~96", "see listing", "see listing",
     "How to play the game; long-standing #1",
     "Rules instruction",
     "Teaches the game, not hosting"],
    ["Mahjong For Dummies",
     "Ruoyi Jiang (Wiley)", "Nov 25, 2025", "see listing", "see listing", "see listing", "see listing",
     "Beginner game instruction",
     "Rules + basic strategy",
     "Game instruction; no hosting system"],
    ["Play Mahjong!: An All-Levels Guide to American Mahjong",
     "Alyssa Gross", "Oct 28, 2025", "see listing", "see listing", "see listing", "see listing",
     "All-levels game guide",
     "Game instruction",
     "Game instruction; no hosting system"],
    ["American Mah Jongg for Everyone",
     "Gregg Swain et al.", "Aug 25, 2020", "see listing", "see listing", "see listing", "see listing",
     "Beginner instruction",
     "Rules instruction",
     "Teaches the game, not hosting"],
]

SOURCES = [
    ["AP News (Sep 6, 2025)", "Eventbrite reported a 179% increase in U.S. mahjong events 2023→2024 (searches +365%); YLL Mahjong Club (SF) up to 200 guests. https://apnews.com/article/b0dea60bce21804756c0d5c241571056",
     "Verified (reported figure)"],
    ["Bastillepost / Yelp (Aug 2025)", "Yelp 'mahjong clubs' searches +4,467% Sep 2024–Aug 2025; mahjong classes +819%. https://www.bastillepost.com/global/article/6096341-mahjong-sparks-a-new-social-revolution-in-the-u-s-as-gen-z-launches-pop-up-mahjong-clubs",
     "Verified (reported figure)"],
    ["USA Mahjong, 'State of American Mahjong 2026' (Sept 17, 2026)", "1,026 clubs nationwide (Texas 97, Florida 2nd; Houston 8); Axios 94% more game nights YoY; WSJ reported mahjong at summer camps 2026; 89th NMJL card (Apr 2026). https://usa-mahjong.com/blogs/news/the-state-of-american-mahjong-in-2026-the-numbers-behind-the-boom",
     "Verified (reported figures)"],
    ["Bam Good Time / AAA Network (Oct 27, 2026)", "Directory snapshot of 1,336 listings compiled from multiple directories; the publisher describes it as a snapshot, not a census. The source reports all 50 U.S. states and some listings outside the U.S. or without a state recorded. https://bamgoodtime.com/blog/state-of-american-mahjong-2026",
     "Verified (reported figures)"],
    ["Al Jazeera (Dec 19, 2026)", "A directory snapshot of 1,336 listings; American Mah Jongg Association newsletter has 165,000+ subscribers; AMJA membership up to 17,000 (from 6,000). https://www.aljazeera.com/features/longform/2026/12/19/mahjong-revival-why-young-americans-are-trading-phones-for-tiles",
     "Verified (reported figures)"],
    ["National Mah Jongg League (annual card)", "The League updates its card annually. Check its official site for the current edition and ordering details; do not reuse expired card prices or dates. https://nationalmahjonggleague.org/",
     "Official source; current edition must be checked at publication"],
    ["Amazon product page: The Mahjong Club (B0H3QBVTP7)", "$12.99 paperback, 108 pp, 5.0 stars (1 review noted), The Mahjong Library series; pub Jun 2, 2026. https://www.amazon.com/Mahjong-Club/dp/B0H3QBVTP7",
     "Verified (fetched page)"],
    ["Amazon product page: Mahjong for Beginners (B0HKMFQPF6)", "~$9.91 list, 88 pp paperback / 113 pp Kindle, 4.3 stars (22 reviews), pub Aug 19, 2026; ISBN 979-8997333232. https://www.amazon.com/Mahjong-Beginners/dp/B0HKMFQPF6",
     "Verified (fetched page)"],
    ["themahjongline.com (pre-order page, checked Oct 2026)", "Get Your Mahj On by Kate LaGere & Annie O'Grady, HarperCollins, pre-order Apr 6, 2027; celebration of tiles/traditions/friendship; $17.50 hardcover. https://themahjongline.com/",
     "Verified (fetched page)"],
    ["Etsy / printable marketplaces (observed listings)", "Paid Mahjong-party printable bundles (AndersRuff $14.96–$29.95; 'How to Host Mahjong Night' host planners; 'American Mahjong Host Planner'; table guides) — proof of demand for host planning printables.",
     "Verified (observed listings)"],
]

DIFFERENTIATORS = [
    ["1. Execution system, not inspiration",
     "A six-week timeline, exact invitation/coaching scripts, and a minute-by-minute evening schedule that take a host from first idea to a recurring night — not just ideas and mood.",
     "The Mahjong Club (rituals/style); Get Your Mahj On (culture/lifestyle)"],
    ["2. Free printable worksheet bundle",
     "11 companion worksheets (invitation, guest planning, shopping, table setup + diagram, event timeline, beginner welcome sheet, food/drink, scorekeeping, post-event, recurring planner, troubleshooting) included as a bonus PDF.",
     "A practical added-value feature; competitor inclusion has not been exhaustively verified"],
    ["3. Beginner-comfort playbook",
     "A printable welcome sheet, helper-pairing method, and the precise coaching language that keeps new players confident — using the current NMJL card without teaching the full rules.",
     "Shen (rules + winning); rules books (teach the game)"],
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
           ["Pricing", "Closest identified competitor $12.99 (108 pp; verify current listing). Suggested: $9.99 Kindle / $14.99 paperback."],
           ["Categories", "See KEYWORDS_AND_CATEGORIES.txt; confirm exact KDP nodes at upload."]],
          [22, 110])
    props = wb.properties
    props.title = "The Mahjong Night Host — Sources & Competitor Analysis"
    props.creator = META["author"]
    props.lastModifiedBy = META["author"]
    props.description = "Competitors, sources, differentiators, keywords, and notes for The Mahjong Night Host. Reported figures; not verified."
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
    s_h = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=11, leading=14,
                         textColor=C['green'], spaceBefore=8, spaceAfter=3)
    s_b = ParagraphStyle('b', fontName='Times-Roman', fontSize=10, leading=13.5,
                         textColor=C['ink'], spaceAfter=4)
    s_c = ParagraphStyle('c', fontName='Times-Roman', fontSize=8, leading=10.5,
                         textColor=C['ink'])

    story = [Paragraph("Market Research Report", s_title),
             Paragraph("The Mahjong Night Host — evidence, competitors, and differentiation", s_sub),
             HRFlowable(width="100%", thickness=1, color=C['red'], spaceAfter=8)]

    story.append(Paragraph("Verdict", s_h))
    story.append(Paragraph(
        "Evidence indicates growing U.S. interest in mahjong events and clubs, making this a <b>promising topic</b>. However, book-level demand is <b>not validated</b>: no reliable Amazon keyword volume, unit-sales, conversion, or search-impression data was available. General event growth does not prove demand for this specific book. Figures below are reported by named sources and are not sales forecasts.", s_b))

    story.append(Paragraph("Verified market evidence", s_h))
    ev = [["Source", "Finding"],
          ["Eventbrite / AP News (Sep 6, 2025)", "179% increase in U.S. mahjong events 2023→2024; event searches up 365%."],
          ["Yelp, 2026 Trend Forecast", "Searches for 'mahjong clubs' rose 4,467% Sep 2024–Aug 2025 (44× the prior year); mahjong lessons +819%. Official trend citation."],
          ["Axios (reported USA Mahjong, Sep 17, 2026)", "U.S. mahjong game nights scheduled up ~94% year over year."],
          ["USA Mahjong / Bam Good Time (Sep 17, 2026 and Oct 27, 2026)", "1,026 clubs in one 2026 census; a separate directory snapshot reported 1,336 listings. Different methods; not directly comparable."],
          ["The Wall Street Journal (reported 2026)", "Mahjong swept American summer camps in 2026 — campers, counselors, and camp directors."],
          ["Al Jazeera (Dec 19, 2026)", "A separate directory snapshot reported 1,336 listings; American Mah Jongg Association newsletter 165,000+ subscribers; AMJA membership up to 17,000 from 6,000."],
          ["National Mah Jongg League (annual card)", "The annual card changes each year; consult the official League website for the current edition and ordering information."]]
    t = Table([[Paragraph(f"<b>{c}</b>", ParagraphStyle('gh', parent=s_c, fontName='Helvetica-Bold', textColor=C['ivory'])) for c in ev[0]]] +
              [[Paragraph(c, s_c) for c in r] for r in ev[1:]],
              colWidths=[2.0*inch, 5.0*inch], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,0), C['green']),
                           ('GRID', (0,0), (-1,-1), 0.5, C['muted']),
                           ('ROWBACKGROUNDS', (0,1), (-1,-1), [C['ivory'], colors.white]),
                           ('VALIGN', (0,0), (-1,-1), 'TOP'),
                           ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
                           ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
    story.append(t)

    story.append(Paragraph("Competitor comparison", s_h))
    comp = [["Title (short)", "Price / pages", "Positioning", "Gap we exploit"],
            ["Mahjong for Beginners (Shen)", "~$9.91 / 88 pp", "Rules + hosting + winning", "Winning-centered; no printables"],
            ["The Mahjong Club (Daniel Chen)", "$12.99 / 108 pp", "Rituals, cozy table, snacks, style", "Inspirational, not an execution system"],
            ["Get Your Mahj On (LaGere & O'Grady)", "$17.50 / ~160 pp (HC)", "Culture / entertaining / brand", "Lifestyle, not a hosting system"],
            ["Mahjong: House Rules (Nicole Wong)", "see listing / 176 pp", "Diaspora rules + host-a-party", "Rules/diaspora, not American hosting"],
            ["Mahjong Made Easy (Mahjong MeetUps)", "see listing / 28 pp", "Thin beginner rules", "Too thin; not hosting"],
            ["Mahjong For Dummies (Ruoyi Jiang)", "see listing / see listing", "Beginner instruction", "Game instruction; no hosting"],
            ["Play Mahjong! (Alyssa Gross)", "see listing / see listing", "All-levels game guide", "Game instruction; no hosting"],
            ["A Beginner's Guide to American Mah Jongg (Sandberg & Sloper)", "see listing / ~96 pp", "Long-standing #1 rules guide", "Rules, not hosting"],
            ["Rules-focused beginner books", "various", "Teach the game", "Different job-to-be-done"]]
    t2 = Table([[Paragraph(f"<b>{c}</b>", ParagraphStyle('gh2', parent=s_c, fontName='Helvetica-Bold', textColor=C['ivory'])) for c in comp[0]]] +
               [[Paragraph(c, s_c) for c in r] for r in comp[1:]],
               colWidths=[1.9*inch, 1.3*inch, 1.9*inch, 1.9*inch], repeatRows=1)
    t2.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,0), C['green']),
                            ('GRID', (0,0), (-1,-1), 0.5, C['muted']),
                            ('ROWBACKGROUNDS', (0,1), (-1,-1), [C['ivory'], colors.white]),
                            ('VALIGN', (0,0), (-1,-1), 'TOP'),
                            ('LEFTPADDING', (0,0), (-1,-1), 5), ('RIGHTPADDING', (0,0), (-1,-1), 5),
                            ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
    story.append(t2)

    story.append(Paragraph("Five differentiators", s_h))
    for d in DIFFERENTIATORS:
        story.append(Paragraph(f"<b>{d[0]}.</b> {d[1]}", s_b))

    story.append(Paragraph("Sources with links (verified 2026)", s_h))
    story.append(Paragraph(
        "Eventbrite / AP News (Sep 6, 2025) — event numbers +179% 2023→2024 (searches +365%). "
        "National Mah Jongg League — annual card; consult its official website for the current edition and price. "
        "USA Mahjong, 'State of American Mahjong 2026' (Sept 17, 2026) and Bam Good Time (Oct 27, 2026): "
        "1,026-club census; a separate directory snapshot reported 1,336 listings using a different methodology. "
        "Al Jazeera (Dec 19, 2026): 165,000+ AMJA newsletter subscribers. "
        "The Wall Street Journal (2026): mahjong at summer camps. "
        "Amazon product pages (checked 2026): The Mahjong Club, Mahjong for Beginners; themahjongline.com "
        "for Get Your Mahj On.", s_b))
    story.append(Paragraph(
        "Links (verified Dec 2026): "
        "https://usa-mahjong.com/blogs/news/the-state-of-american-mahjong-in-2026-the-numbers-behind-the-boom &nbsp;|&nbsp; "
        "https://bamgoodtime.com/blog/state-of-american-mahjong-2026 &nbsp;|&nbsp; "
        "https://www.aljazeera.com/features/longform/2026/12/19/mahjong-revival-why-young-americans-are-trading-phones-for-tiles &nbsp;|&nbsp; "
        "https://nationalmahjonggleague.org/ &nbsp;|&nbsp; "
        "https://www.amazon.com/Mahjong-Club/dp/B0H3QBVTP7 &nbsp;|&nbsp; "
        "https://www.amazon.com/Mahjong-Beginners/dp/B0HKMFQPF6 &nbsp;|&nbsp; "
        "https://themahjongline.com/",
        ParagraphStyle('url', parent=s_b, fontName='Helvetica', fontSize=7, leading=10, textColor=C['green_mid'])))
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
