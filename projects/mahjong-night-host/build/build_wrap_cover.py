#!/usr/bin/env python3
"""KDP paperback wrap cover — front + spine + back, generated from the final
interior page count. Design (front + back) reuses the approved front cover
design language (ivory/green/crimson, original vector-style tiles).

SPEC (6x9 paperback):
- Trim:           6.00 x 9.00 in
- Bleed:          0.125 in on all sides (front/back panels 6.25 x 9.25 in)
- Res:            300 DPI, RGB JPEG
- Spine width:    ESTIMATE from page count (pages x 0.0025 in). This is an
                  industry rule-of-thumb used only to size the panel; the
                  final spine width is what KDP computes at submission time.
                  Verify with KDP's live previewer / spine-width calculator
                  before upload. Spine must NOT be treated as exact.
- Front panel:    the approved front-cover image scaled to the 6.25 x 9.25 in panel.
- Back panel:     ivory field, crimson rule, factual blurb, author name, and a
                  marked "barcode area" placeholder (the barcode is assigned
                  by Amazon KDP at publication; do not print your own).
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from lib import RGB, META

OUT = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")),
                   "output", "KDP_WRAP_COVER.jpg")
SPECS = os.path.join(os.path.dirname(OUT), "KDP_WRAP_COVER_SPECS.txt")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

IVORY = RGB["ivory"]
GREEN = RGB["green"]
GREEN_DARK = RGB["green_dark"]
GREEN_MID = RGB["green_mid"]
RED = RGB["red"]
INK = RGB["ink"]
MUTED = RGB["muted"]
GOLD = (216, 196, 138)
TILE = (236, 229, 214)

TRIM_W_IN, TRIM_H_IN = 6.0, 9.0
BLEED_IN = 0.125
PANEL_W_IN = TRIM_W_IN + 2 * BLEED_IN      # 6.25
PANEL_H_IN = TRIM_H_IN + 2 * BLEED_IN      # 9.25
DPI = 300
INTERIOR_PAGES = 73                        # final interior page count (see FINAL_BOOK.pdf)
SPINE_IN_ESTIMATE = INTERIOR_PAGES * 0.0025

W = int(round((2 * PANEL_W_IN + SPINE_IN_ESTIMATE) * DPI))
H = int(round(PANEL_H_IN * DPI))
PANEL_PX = int(round(PANEL_W_IN * DPI))
SPINE_PX = int(round(SPINE_IN_ESTIMATE * DPI))

FRONT_X = 0
SPINE_X = PANEL_PX
BACK_X = PANEL_PX + SPINE_PX
BACK_PX = PANEL_PX


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_w or not line:
            line = trial
        else:
            lines.append(line); line = word
    if line:
        lines.append(line)
    return lines


def build():
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)

    # --- front panel: approved front cover, full bleed ---
    front = Image.open(os.path.join(os.path.dirname(OUT), "KDP_COVER.jpg"))
    front = front.resize((PANEL_PX, H), Image.LANCZOS)
    img.paste(front, (FRONT_X, 0))

    # --- spine (narrow) ---
    d = ImageDraw.Draw(img)
    d.rectangle([SPINE_X, 0, BACK_X, H], fill=GREEN_DARK)
    d.line([SPINE_X, 0, SPINE_X, H], fill=RED, width=2)
    d.line([BACK_X, 0, BACK_X, H], fill=RED, width=2)

    spine_txt = "THE MAHJONG NIGHT HOST  ·  " + META["author"].upper()
    f = font(SANS_B, 28)
    w_text = d.textbbox((0, 0), spine_txt, font=f)[2]
    tmp = Image.new("RGBA", (int(w_text) + 20, 40), (0, 0, 0, 0))
    tp = ImageDraw.Draw(tmp)
    tp.text((10, 2), spine_txt, font=f, fill=(232, 218, 178, 255))
    tmp = tmp.rotate(90, expand=True)          # now (40 x w_text+20)
    img.paste(tmp, (SPINE_X + (SPINE_PX - 40) // 2, (H - (w_text + 20)) // 2), tmp)

    # --- back panel ---
    d = ImageDraw.Draw(img)
    d.rectangle([BACK_X, 0, W, H], fill=IVORY)
    # green top sliver with gold text
    d.rectangle([BACK_X, 0, W, 110], fill=GREEN)
    d.text((BACK_X + 60, 44), "A HOST'S GUIDE TO AMERICAN MAHJONG",
           font=font(SANS_B, 22), fill=GOLD)
    # crimson rule
    d.rectangle([BACK_X, 112, W, 122], fill=RED)

    # title block
    tx = BACK_X + 70
    tw = BACK_PX - 140
    ty = 250
    d.text((tx, ty), "The Mahjong", font=font(SERIF_B, 66), fill=GREEN)
    d.text((tx, ty + 76), "Night Host", font=font(SERIF_B, 66), fill=GREEN)
    d.text((tx, ty + 168), "How to Plan, Set Up,", font=font(SERIF_I, 30), fill=GREEN_MID)
    d.text((tx, ty + 198), "and Host a Fun, Beautiful,", font=font(SERIF_I, 30), fill=GREEN_MID)
    d.text((tx, ty + 228), "Beginner-Friendly Night.", font=font(SERIF_I, 30), fill=GREEN_MID)

    # factual blurb (from book's own description; owner must approve before upload)
    d.rectangle([tx, ty + 300, tx + tw, ty + 302], fill=RED)
    blurb_y = ty + 330
    blurb = ("This is not a rules manual. It is the hosting system behind a great mahjong night: "
             "a six-week timeline, exact invitation and coaching scripts, table setup and a diagram, "
             "food and drink planning, a minute-by-minute schedule, beginner welcome, troubleshooting, "
             "and how to turn one night into a recurring tradition — plus 11 printable companion worksheets.")
    f_blurb = font(SERIF, 30)
    for line in wrap_text(d, blurb, f_blurb, tw):
        d.text((tx, blurb_y), line, font=f_blurb, fill=INK)
        blurb_y += 44

    # author line
    auth_y = blurb_y + 40
    d.text((tx, auth_y), "BY " + META["author"].upper(), font=font(SANS_B, 30), fill=GREEN)
    d.rectangle([tx, auth_y + 44, tx + 240, auth_y + 50], fill=RED)

    # honest specification note
    spec_y = H - 320
    d.text((tx, spec_y), "Front cover artwork by original vector-style design;",
           font=font(SANS, 22), fill=MUTED)
    d.text((tx, spec_y + 28), "interior and worksheets as one KDP publication.",
           font=font(SANS, 22), fill=MUTED)

    # barcode area — marked placeholder (barcode assigned by KDP at publication)
    bc_y = H - 175
    d.rectangle([tx, bc_y, tx + tw, bc_y + 130], outline=MUTED, width=2)
    d.text((tx + 20, bc_y + 18), "BARCODE AREA",
           font=font(SANS_B, 24), fill=MUTED)
    d.text((tx + 20, bc_y + 56), "Assigned by Amazon KDP at publication. Do not print your own barcode.",
           font=font(SANS, 20), fill=MUTED)

    # bottom green+crimson trim (matches front design)
    d.rectangle([BACK_X, H - 110, W, H], fill=GREEN)
    d.rectangle([BACK_X, H - 124, W, H - 110], fill=RED)

    img.save(OUT, "JPEG", quality=95)
    print("Wrap cover written:", OUT, img.size)

    sep = "=" * 62
    specs = (
        "KDP WRAP COVER — SPECIFICATION\n"
        + sep + "\n"
        f"Trim: {TRIM_W_IN}\" x {TRIM_H_IN}\" (6x9)\n"
        f"Bleed: {BLEED_IN}\" on all sides\n"
        f"Front/back panel: {PANEL_W_IN}\" x {PANEL_H_IN}\" ({PANEL_PX} x {H} px at {DPI} DPI)\n"
        f"Total canvas: {W} x {H} px ({W/DPI:.3f}\" x {PANEL_H_IN:.3f}\")\n"
        f"Spine width: {SPINE_IN_ESTIMATE:.4f}\" (ESTIMATE — pages x 0.0025\" = {INTERIOR_PAGES} pages x 0.0025\"; KDP computes the final spine at submission time — VERIFY with the live KDP previewer)\n"
        f"Resolution: {DPI} DPI, RGB JPEG quality 95\n"
        "Orientation: front | spine | back (left to right)\n"
        "Spine text reads bottom-to-top.\n"
        "Copyright 2026, Saqib Hayat, Independently published.\n"
        "Barcode: assigned by Amazon KDP at publication (not printed in this file).\n"
        "IMPORTANT: This wrap cover was generated with an estimated spine width.\n"
        "Do NOT submit it without first confirming the final spine width and\n"
        "previewer layout in KDP's live setup flow.\n"
    )
    with open(SPECS, "w") as f:
        f.write(specs)
    print("Specs written:", SPECS)


if __name__ == "__main__":
    build()
