#!/usr/bin/env python3
"""Generate COMPANION_WORKSHEETS.pdf — 10 printable worksheets."""
import os
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, HRFlowable, NextPageTemplate)
from reportlab.pdfgen import canvas

from reportlab.lib.colors import HexColor
from lib import PALETTE, META

C = {k: HexColor(v) for k, v in PALETTE.items()}

OUT = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")), "output", "COMPANION_WORKSHEETS.pdf")

PAGE_W, PAGE_H = LETTER
MARGIN = 0.75 * inch

def header_footer(canv, doc):
    canv.saveState()
    canv.setStrokeColor(C['green'])
    canv.setLineWidth(1.5)
    canv.line(MARGIN, PAGE_H - 0.55*inch, PAGE_W - MARGIN, PAGE_H - 0.55*inch)
    canv.setFont("Helvetica-Bold", 8)
    canv.setFillColor(C['green'])
    canv.drawString(MARGIN, PAGE_H - 0.45*inch, "THE MAHJONG NIGHT HOST")
    canv.setFont("Helvetica", 8)
    canv.setFillColor(C['muted'])
    canv.drawRightString(PAGE_W - MARGIN, PAGE_H - 0.45*inch, "Companion Worksheets")
    canv.setFont("Helvetica", 8)
    canv.drawCentredString(PAGE_W/2, 0.5*inch, f"Page {doc.page}")
    canv.setFont("Helvetica-Oblique", 7)
    canv.drawCentredString(PAGE_W/2, 0.36*inch,
        "For personal use. Not an official NMJL publication; scoring references are for host convenience only.")
    canv.restoreState()

def title_page(canv, doc):
    canv.saveState()
    canv.setFillColor(C['ivory'])
    canv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    canv.setFillColor(C['green'])
    canv.rect(0, PAGE_H - 1.1*inch, PAGE_W, 1.1*inch, stroke=0, fill=1)
    canv.setFillColor(C['ivory'])
    canv.setFont("Helvetica-Bold", 11)
    canv.drawCentredString(PAGE_W/2, PAGE_H - 0.7*inch, "THE MAHJONG NIGHT HOST")
    canv.setFillColor(C['green'])
    canv.setFont("Times-Bold", 30)
    canv.drawCentredString(PAGE_W/2, PAGE_H - 2.4*inch, "Companion Worksheets")
    canv.setFillColor(C['ink'])
    canv.setFont("Times-Italic", 13)
    canv.drawCentredString(PAGE_W/2, PAGE_H - 2.9*inch,
        "Eleven printable tools to plan, set up, and run a beautiful mahjong night.")
    canv.setFillColor(C['muted'])
    canv.setFont("Times-Roman", 11)
    items = [
        "1. Mahjong Night Invitation Template",
        "2. Guest Planning Sheet",
        "3. Shopping and Preparation Checklist",
        "4. Table Setup Checklist",
        "5. Event Timeline",
        "6. Beginner Guest Welcome Sheet",
        "7. Food and Drink Planning Worksheet",
        "8. Seating and Scorekeeping Tracker",
        "9. Post-Event Checklist",
        "10. Recurring Mahjong Night Planner",
        "11. Troubleshooting Reference",
    ]
    y = PAGE_H - 3.7*inch
    for it in items:
        canv.drawString(PAGE_W/2 - 2.2*inch, y, it)
        y -= 0.32*inch
    canv.setFont("Helvetica-Oblique", 9)
    canv.drawCentredString(PAGE_W/2, 1.0*inch,
        "Print on letter paper. Check boxes with a pen; fill blanks by hand.")
    canv.restoreState()

doc = BaseDocTemplate(OUT, pagesize=LETTER,
                      leftMargin=MARGIN, rightMargin=MARGIN,
                      topMargin=0.85*inch, bottomMargin=0.7*inch,
                      title="The Mahjong Night Host — Companion Worksheets",
                      author=META['author'])
frame = Frame(MARGIN, 0.7*inch, PAGE_W - 2*MARGIN, PAGE_H - 1.55*inch, id='main')
doc.addPageTemplates([PageTemplate(id='title', frames=[frame], onPage=title_page),
                      PageTemplate(id='main', frames=[frame], onPage=header_footer)])

s_title = ParagraphStyle('wsTitle', fontName='Times-Bold', fontSize=20, leading=24,
                         textColor=C['green'], alignment=TA_CENTER, spaceAfter=2)
s_sub = ParagraphStyle('wsSub', fontName='Times-Italic', fontSize=11, leading=14,
                       textColor=C['muted'], alignment=TA_CENTER, spaceAfter=10)
s_h = ParagraphStyle('wsH', fontName='Helvetica-Bold', fontSize=10, leading=13,
                     textColor=C['green'], spaceBefore=10, spaceAfter=4)
s_body = ParagraphStyle('wsBody', fontName='Times-Roman', fontSize=11, leading=15,
                        textColor=C['ink'], spaceAfter=6)
s_small = ParagraphStyle('wsSmall', fontName='Times-Italic', fontSize=9.5, leading=13,
                         textColor=C['muted'], spaceAfter=8)

story = [NextPageTemplate('main'), PageBreak()]

def ws(num, title, subtitle, body_items):
    story.append(Paragraph(f"Worksheet {num}", ParagraphStyle('k', parent=s_sub, fontName='Helvetica-Bold', fontSize=9, textColor=C['red'], spaceAfter=2)))
    story.append(Paragraph(title, s_title))
    story.append(Paragraph(subtitle, s_sub))
    story.append(HRFlowable(width="100%", thickness=1, color=C['red'], spaceAfter=10))
    for it in body_items:
        story.append(it)
    story.append(PageBreak())

def P(text, style=s_body):
    return Paragraph(text, style)

def blank_line(label="", width=3.4):
    t = Table([[Paragraph(label, s_body), ""]], colWidths=[1.9*inch, width*inch])
    t.setStyle(TableStyle([
        ('LINEBELOW', (1,0), (1,0), 0.6, C['muted']),
        ('VALIGN', (0,0), (-1,-1), 'BOTTOM'),
        ('LEFTPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    return t

def check_row(text):
    t = Table([[Paragraph("[  ]", ParagraphStyle('cb', fontName='Helvetica-Bold', fontSize=10, textColor=C['green'])),
                Paragraph(text, s_body)]], colWidths=[0.35*inch, 6.1*inch])
    t.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'),
                           ('LEFTPADDING', (0,0), (-1,-1), 2),
                           ('BOTTOMPADDING', (0,0), (-1,-1), 2)]))
    return t

def grid(headers, rows, widths):
    data = [[Paragraph(f"<b>{h}</b>", ParagraphStyle('gh', fontName='Helvetica-Bold', fontSize=9, leading=11, textColor=C['ivory'])) for h in headers]]
    for r in rows:
        data.append([Paragraph(c, ParagraphStyle('gc', fontName='Times-Roman', fontSize=10, leading=13, textColor=C['ink'])) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C['green']),
        ('GRID', (0,0), (-1,-1), 0.5, C['muted']),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [C['ivory'], colors.white]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    return t

# ---- 1. Invitation template ----
ws(1, "Mahjong Night Invitation Template",
   "Fill in the blanks, then send by text, email, or print. Keep it warm and clear.",
   [P("Host: ______________________________ &nbsp;&nbsp; Date: ______________________________"),
    P("Time: ______________________________ &nbsp;&nbsp; Place: ______________________________"),
    P("Variant: American Mahjong &nbsp;|&nbsp; Card year: ______________ &nbsp;|&nbsp; Stakes: ______________"),
    P("Please bring: ______________________________"),
    P("Please wear/bring: ______________________________"),
    P("Beginners welcome?  [&nbsp;&nbsp;] Yes — we'll teach you &nbsp;&nbsp; [&nbsp;&nbsp;] No — players only"),
    P("RSVP by: ______________________________ &nbsp; (text/email: ______________________________ )"),
    P("Notes: _______________________________________________________________"),
    P("_______________________________________________________________"),
    P("Sample wording:", s_h),
    P("“You're invited to a mahjong night at my place! No experience needed — we'll teach you as we play. "
      "Come hungry, come curious, and bring your best game face. Food, drinks, and all the tiles are on me. "
      "We start at 7 sharp and play until about 10:30. Let me know if you can make it!”", s_small),
    P("Keep the invite short. The three things guests need: when, where, and whether beginners are welcome.", s_small),
   ])

# ---- 2. Guest planning sheet ----
ws(2, "Guest Planning Sheet",
   "Decide who comes, how many tables that means, and what to tell each guest.",
   [grid(["Guest", "Experience", "Dietary / needs", "Bringing", "RSVP"],
         [["", "", "", "", ""] for _ in range(10)],
         [1.6*inch, 1.2*inch, 1.6*inch, 1.2*inch, 0.9*inch]),
    P("Table count: ______ &nbsp;&nbsp; Sets needed: ______ &nbsp;&nbsp; Helpers (experienced): ______", s_h),
    P("Pairing notes (who sits well together, who should not):", s_h),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
    P("Reminders to send: _______________________________________________________________", s_h),
   ])

# ---- 3. Shopping & prep checklist ----
ws(3, "Shopping and Preparation Checklist",
   "Work top to bottom. Check off as you buy and prep so nothing is left to the last hour.",
   [check_row("Confirm date, time, and guest count; send invitations."),
    check_row("Confirm variant (American) and card year; order card if needed."),
    check_row("Count sets, racks, dice, wind indicator, and score sheets."),
    check_row("Buy batch-drink ingredients (non-alcoholic + optional wine)."),
    check_row("Buy one-hand snacks; check dietary restrictions."),
    check_row("Buy napkins, cups, ice, and a small trash bowl."),
    check_row("Buy or borrow a tablecloth and any table decor."),
    check_row("Print: beginner welcome sheets, score sheets, this checklist."),
    check_row("Prep batch drink; refrigerate."),
    check_row("Make space: clear table, set chairs, arrange sideboard."),
    check_row("Set out sets, racks, cards, and score sheets at each seat."),
    check_row("Charge phone; queue a playlist; set thermostat."),
    P("Shopping list (write your items):", s_h),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
   ])

# ---- 4. Table setup checklist ----
ws(4, "Table Setup Checklist",
   "Run this 30 minutes before guests arrive so the room is calm when the doorbell rings.",
   [check_row("Tablecloth on; play surface clear of food and drinks."),
    check_row("One set per table; tiles clean and complete."),
    check_row("Rack + pusher at each seat; tiles in rack."),
    check_row("Current NMJL card at each seat."),
    check_row("Wind indicator and dice at each table."),
    check_row("Score sheet and pen at each table."),
    check_row("Beginner welcome sheet at each beginner's seat."),
    check_row("Sideboard set: batch drink, cups, ice, snacks, napkins."),
    check_row("Water station away from tiles; coasters out."),
    check_row("Lighting warm and even; no glare on tiles."),
    check_row("Music queued low; thermostat set."),
    check_row("Bathroom stocked; coat area clear."),
    P("Per-seat layout (left to right): rack → tiles → card → score sheet → drink (on sideboard, not table).", s_small),
    P("Quick table-view diagram (top view):", s_h),
    Table([[Paragraph("", s_small), Paragraph("<b>NORTH</b>", ParagraphStyle('d1', parent=s_small, alignment=TA_CENTER)), Paragraph("", s_small)],
            [Paragraph("<b>WEST</b>", ParagraphStyle('d2', parent=s_small, alignment=TA_CENTER)),
             Paragraph("TABLE", ParagraphStyle('d3', fontName='Helvetica-Bold', fontSize=11, textColor=C['ivory'], alignment=TA_CENTER)),
             Paragraph("<b>EAST</b>", ParagraphStyle('d4', parent=s_small, alignment=TA_CENTER))],
            [Paragraph("", s_small), Paragraph("<b>SOUTH</b>", ParagraphStyle('d5', parent=s_small, alignment=TA_CENTER)), Paragraph("", s_small)]],
           colWidths=[2.2*inch, 2.2*inch, 2.2*inch],
           rowHeights=[0.5*inch, 1.1*inch, 0.5*inch], hAlign='CENTER',
           style=TableStyle([
                ('BACKGROUND', (1,1), (1,1), C['green']),
                ('GRID', (1,1), (1,1), 1, C['green']),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('LEFTPADDING', (0,0), (-1,-1), 2),
                ('RIGHTPADDING', (0,0), (-1,-1), 2),
                ('TOPPADDING', (0,0), (-1,-1), 2),
                ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ])),
   ])

# ---- 5. Event timeline ----
ws(5, "Event Timeline",
   "Fill in your start time; the rest flows from it. Print and keep it in the kitchen.",
   [grid(["Time", "What happens", "Notes"],
         [["______", "Doors open; welcome drinks and arrival snacks", ""],
          ["______", "Guests settle; introductions", ""],
          ["______", "Quick orientation (beginners) / build the wall", ""],
          ["______", "First hand begins", ""],
          ["______", "Midway break: food, drinks, photo, rotation", ""],
          ["______", "Second half of play", ""],
          ["______", "Last hand; announce next date", ""],
          ["______", "Goodbyes; begin tidy-up", ""]],
         [1.1*inch, 3.2*inch, 2.2*inch]),
    P("Start time: __________ &nbsp;&nbsp; Hard end time: __________ &nbsp;&nbsp; Next date announced: __________", s_h),
    P("Keep the end time. A night that ends on time is a night people come back to.", s_small),
   ])

# ---- 6. Beginner welcome sheet ----
ws(6, "Beginner Guest Welcome Sheet",
   "Print one per beginner and place it at their seat. This page does the teaching so you don't have to.",
   [P("Welcome! Here's how tonight works:", s_h),
    P("1. <b>Your tiles</b> are in your rack. Keep them facing you so only you can see them."),
    P("2. <b>Your card</b> (the printed list) shows the winning patterns. You don't need to memorize it — read it."),
    P("3. <b>On your turn,</b> draw a tile, look at your card, and discard one you don't need."),
    P("4. <b>If a tile you need is discarded,</b> you may call it. Your helper will point this out."),
    P("5. <b>When your hand matches a pattern on the card,</b> call “Mah Jongg!” and show your tiles."),
    P("6. <b>Ask questions anytime.</b> There are no silly questions at this table."),
    P("Your helper tonight: ______________________________", s_h),
    P("Quick words you'll hear:", s_h),
    grid(["Word", "What it means"],
         [["Pung", "Three of a kind"],
          ["Kong", "Four of a kind"],
          ["Pair", "Two of a kind"],
          ["Joker", "Wild tile — can be anything"],
          ["Charleston", "The opening tile pass between players"],
          ["Mah Jongg!", "You have a winning hand"]],
         [1.6*inch, 4.9*inch]),
    P("Relax. Tonight is about fun, not perfection. If you finish one hand, you've won.", s_small),
   ])

# ---- 7. Food & drink worksheet ----
ws(7, "Food and Drink Planning Worksheet",
   "Plan for one-hand eating and drinks that stay off the tiles.",
   [grid(["Item", "Quantity", "Prep / buy", "Dietary OK?"],
         [["", "", "", ""] for _ in range(8)],
         [2.2*inch, 1.1*inch, 1.8*inch, 1.4*inch]),
    P("Batch drink (non-alcoholic): ______________________________________________", s_h),
    P("Optional wine / beer: ______________________________________________", s_h),
    P("Water station location: ______________________________________________", s_h),
    P("Rules of the table: one-hand snacks only; drinks on the sideboard, not the table; "
      "napkins at every seat; no red drinks near the tiles.", s_small),
    P("Allergy / dietary check: ______________________________________________", s_h),
   ])

# ---- 8. Seating & scorekeeping tracker ----
ws(8, "Seating and Scorekeeping Tracker",
   "Track who sat where and keep a simple running score. This is a host convenience sheet, not an official scorecard.",
   [P("Table 1:", s_h),
    grid(["Seat", "Guest", "Score"],
         [["East", "", ""], ["South", "", ""], ["West", "", ""], ["North", "", ""]],
         [1.2*inch, 3.3*inch, 2.0*inch]),
    P("Table 2:", s_h),
    grid(["Seat", "Guest", "Score"],
         [["East", "", ""], ["South", "", ""], ["West", "", ""], ["North", "", ""]],
         [1.2*inch, 3.3*inch, 2.0*inch]),
    P("Hand-by-hand notes (winners, notable hands):", s_h),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
    P("Scoring follows the current NMJL card and your group's agreed house rules. "
      "When in doubt, the card wins.", s_small),
   ])

# ---- 9. Post-event checklist ----
ws(9, "Post-Event Checklist",
   "Do this the next morning while the night is fresh. It makes the next one easier.",
   [check_row("Thank guests (text/photo) and announce the next date."),
    check_row("Count tiles; replace any missing or damaged."),
    check_row("Wipe tiles and racks; store the set clean and sorted."),
    check_row("File score sheets and notes for reference."),
    check_row("Refrigerate or discard perishable food promptly."),
    check_row("Restock: snacks, napkins, cups, ice."),
    check_row("Note what worked and what to change (below)."),
    check_row("Confirm next date, theme, and guest list."),
    P("What worked:", s_h),
    P("_______________________________________________________________"),
    P("What to change next time:", s_h),
    P("_______________________________________________________________"),
    P("Ideas for next time:", s_h),
    P("_______________________________________________________________"),
   ])

# ---- 10. Recurring planner ----
ws(10, "Recurring Mahjong Night Planner",
   "One row per night. Keep this filled in and your tradition runs itself.",
   [grid(["Date", "Theme", "Guests", "Sets", "Notes / next date"],
         [["", "", "", "", ""] for _ in range(8)],
         [1.0*inch, 1.3*inch, 1.5*inch, 0.7*inch, 2.0*inch]),
    P("Cadence: [&nbsp;&nbsp;] Weekly &nbsp; [&nbsp;&nbsp;] Biweekly &nbsp; [&nbsp;&nbsp;] Monthly &nbsp; [&nbsp;&nbsp;] Seasonal", s_h),
    P("Standing rules (card year, stakes, start/end time):", s_h),
    P("_______________________________________________________________"),
    P("_______________________________________________________________"),
    P("The habit that matters: name the next date before anyone leaves.", s_small),
   ])

# ---- 11. Troubleshooting reference ----
ws(11, "Troubleshooting Reference",
   "The one-page quick fix for the snags that always show up.",
   [grid(["Snag", "Fix"],
         [["Guest count not a multiple of 4", "Rotate the sitting-out seat; cap at 4/8/12 next time"],
          ["A tile is missing", "Play friendly; play without the duplicate; look for it at the next reset"],
          ["A beginner is lost", "Pair with a helper; hand them the welcome sheet; celebrate first win"],
          ['Two guests arguing about rules', 'Check the card together; "play it friendly" if unclear; move on'],
          ["Table is too noisy", "Add the mat; lower music; close the door; warn neighbors at the start"],
          ["Food runs out", "Keep snacks on the sideboard; send one guest for a refill"],
          ["Someone drinks too much", "Serve water; non-driving role; offer a ride or a couch"],
          ["Night runs long", "Start wrapping at the stated wind-down; protect the next date"],
          ["Night fizzles early", "Check start time, table size, and helper plan; announce the next date"],
          ["An early leave", "Thank them; note it on the tracker; don't make it a thing"],
          ['Group argues about stakes/card', 'Set both before invites go out; \"tonight is [year] card\"'],
          ["Beginners all new", "One learn-to-play resource; first hour guided practice; skip score pressure"]],
         [2.4*inch, 4.4*inch]),
    P("Rule of thumb: the relationship matters more than the point. Stay calm, gather facts, fix fast.", s_small),
   ])

# Remove the trailing PageBreak so we don't get a blank final page
while story and isinstance(story[-1], PageBreak):
    story.pop()

doc.build(story)
print("Worksheets written:", OUT)
