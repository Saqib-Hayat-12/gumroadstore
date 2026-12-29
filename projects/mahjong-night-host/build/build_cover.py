#!/usr/bin/env python3
"""Generate KDP_COVER.jpg (1600x2560) and interior sample pages (PNG) with Pillow.

SUPERSEDED — the production cover is built by build_cover_v2.py (1600x2400, exact 6:9).
This script is kept for reference and for regenerating interior sample pages.
Design: ivory background, deep green band, restrained red accent.
Original vector-style mahjong tile motif drawn with Pillow shapes (no copied art).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

from lib import RGB, META

OUT_DIR = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")), "output")
ASSETS = os.path.join(OUT_DIR, "assets")
os.makedirs(ASSETS, exist_ok=True)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"  # no italic installed; regular used
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

IVORY = RGB["ivory"]
IVORY_CARD = RGB["ivory_card"]
GREEN = RGB["green"]
GREEN_DARK = RGB["green_dark"]
GREEN_MID = RGB["green_mid"]
RED = RGB["red"]
INK = RGB["ink"]
MUTED = RGB["muted"]
STONE = RGB["stone"]
WHITE = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    w = bbox[2] - bbox[0]
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return bbox[3] - bbox[1]


def draw_tile(draw, cx, cy, w, h, face, symbol, accent):
    """Draw a stylized mahjong tile: rounded rect, inner border, symbol."""
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    r = int(w * 0.14)
    # body
    draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=IVORY_CARD, outline=GREEN, width=max(3, w // 40))
    # inner border
    pad = int(w * 0.10)
    draw.rounded_rectangle([x0 + pad, y0 + pad, x1 - pad, y1 - pad], radius=max(4, r // 2),
                           outline=accent, width=max(2, w // 70))
    # symbol text
    f = font(SERIF_B, int(h * 0.34))
    bbox = draw.textbbox((0, 0), symbol, font=f)
    sw, sh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - sw / 2 - bbox[0], cy - sh / 2 - bbox[1]), symbol, font=f, fill=accent)
    # small face label
    fl = font(SANS_B, int(h * 0.10))
    bbox = draw.textbbox((0, 0), face, font=fl)
    fw = bbox[2] - bbox[0]
    draw.text((cx - fw / 2, y1 - pad - int(h * 0.16)), face, font=fl, fill=MUTED)


def draw_cover():
    W, H = 1600, 2560
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)

    # Deep green top band
    d.rectangle([0, 0, W, 300], fill=GREEN)
    # thin red rule under band
    d.rectangle([0, 300, W, 316], fill=RED)
    # series tag in band
    centered(d, W / 2, 118, META["series_tag"], font(SANS_B, 34), IVORY)
    centered(d, W / 2, 176, "A PRACTICAL GUIDE FOR AMERICAN MAHJONG HOSTS",
             font(SANS, 26), RGB["stone"])

    # Title block
    y = 430
    y += centered(d, W / 2, y, "The Mahjong", font(SERIF_B, 150), GREEN) + 10
    y += centered(d, W / 2, y, "Night Host", font(SERIF_B, 150), GREEN) + 44
    # red rule (below descenders)
    d.rectangle([W / 2 - 220, y, W / 2 + 220, y + 6], fill=RED)
    y += 40
    # Subtitle (wrapped manually)
    sub_lines = [
        "How to Plan, Set Up, and Host a",
        "Fun, Beautiful, Beginner-Friendly",
        "Mahjong Night",
    ]
    for ln in sub_lines:
        y += centered(d, W / 2, y, ln, font(SERIF_I, 52), INK) + 8
    y += 60

    # Tile motif row: three tiles
    tile_w, tile_h = 300, 400
    cy = y + tile_h / 2 + 20
    gap = 60
    total = 3 * tile_w + 2 * gap
    x = (W - total) / 2
    tiles = [("BAM", "1", RED), ("DOT", "5", GREEN), ("CRK", "9", RED)]
    for i, (face, sym, acc) in enumerate(tiles):
        cx = x + tile_w / 2 + i * (tile_w + gap)
        # slight rotation feel via offset
        off = 0 if i != 1 else -18
        draw_tile(d, cx, cy + off, tile_w, tile_h, face, sym, acc)

    # Tagline under tiles to balance the ivory field
    tag_y = cy + tile_h / 2 + 90
    centered(d, W / 2, tag_y, "Plan it. Set it up. Play it.", font(SERIF_I, 44), GREEN_MID)
    tag_y += 70
    d.rectangle([W / 2 - 120, tag_y, W / 2 + 120, tag_y + 4], fill=STONE)

    # Bottom green band with author
    band_y = H - 330
    d.rectangle([0, band_y, W, H], fill=GREEN)
    d.rectangle([0, band_y, W, band_y + 14], fill=RED)
    centered(d, W / 2, band_y + 90, META["author"], font(SERIF_B, 64), IVORY)
    centered(d, W / 2, band_y + 180, META["publisher"], font(SANS, 34), RGB["stone"])
    centered(d, W / 2, band_y + 240, "Includes 10 printable companion worksheets",
             font(SERIF_I, 34), IVORY)

    out = os.path.join(OUT_DIR, "KDP_COVER.jpg")
    img.save(out, "JPEG", quality=95)
    print("Cover written:", out, img.size)
    return img


def wrap_text(d, text, fnt, max_w):
    """Greedy word-wrap using measured text width."""
    words = text.split()
    lines, line = [], ""
    for w in words:
        test = (line + " " + w).strip()
        if d.textlength(test, font=fnt) > max_w:
            if line:
                lines.append(line)
            line = w
        else:
            line = test
    if line:
        lines.append(line)
    return lines


def draw_sample_page(kind, out_name):
    """Interior sample pages: 1200x1800 (6x9 @200dpi) rendered as PNG previews."""
    W, H = 1200, 1800
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    # running head
    d.text((90, 70), "THE MAHJONG NIGHT HOST", font=font(SANS_B, 26), fill=GREEN)
    d.line([90, 110, W - 90, 110], fill=STONE, width=2)
    y = 170
    max_w = W - 180  # 90px margins each side

    if kind == "chapter":
        centered(d, W / 2, y, "CHAPTER 8", font(SANS_B, 30), RED)
        y += 60
        y += centered(d, W / 2, y, "Welcome Beginners:", font(SERIF_B, 64), GREEN) + 6
        y += centered(d, W / 2, y, "Help New Players Fall in Love", font(SERIF_B, 64), GREEN) + 30
        d.rectangle([W / 2 - 140, y, W / 2 + 140, y + 4], fill=RED)
        y += 40
        body = [
            "The moment a beginner sits down at your table, your job changes. You are no longer "
            "just a player — you are the reason they will either fall in love with mahjong or "
            "decide it is not for them. The good news: you do not need to be a great teacher. "
            "You need a simple system that makes the first hand feel safe.",
            "",
            "Start with the welcome sheet. Place one at each beginner's seat before they arrive. "
            "It explains the five things they need to know in plain language, names their helper, "
            "and gives them a glossary of the words they will hear. That single page does more "
            "than ten minutes of talking, because it is there when you are busy and they are lost.",
            "",
            "Then, pair every beginner with an experienced helper at the same table. The helper's "
            "job is not to play for them — it is to point, to name, to say “that tile is on your "
            "card” and “you can call that.” A beginner who finishes one real hand and does not "
            "feel stupid will come back, tell their friends, and eventually become the helper.",
            "",
            "That flywheel — beginner to player to helper — is what turns a single evening into "
            "a tradition. Your job as host is simply to keep it turning: set the table, pour the "
            "drinks, and say “let's play.”",
        ]
        bf = font(SERIF, 34)
        for para in body:
            if para == "":
                y += 22
                continue
            for ln in wrap_text(d, para, bf, max_w):
                d.text((90, y), ln, font=bf, fill=INK)
                y += 48
            y += 14
    elif kind == "checklist":
        centered(d, W / 2, y, "Table Setup Checklist", font(SERIF_B, 56), GREEN)
        y += 80
        d.rectangle([W / 2 - 140, y, W / 2 + 140, y + 4], fill=RED)
        y += 40
        items = [
            "Tablecloth on; play surface clear of food and drinks.",
            "One set per table; tiles clean and complete.",
            "Rack and pusher at each seat; tiles in the rack.",
            "Current NMJL card at each seat.",
            "Wind indicator and dice at each table.",
            "Score sheet and pen at each table.",
            "Beginner welcome sheet at each beginner's seat.",
            "Sideboard set: batch drink, cups, ice, snacks, napkins.",
            "Water station away from tiles; coasters out.",
            "Lighting warm and even; no glare on tiles.",
            "Music queued low; thermostat set.",
            "Bathroom stocked; coat area clear.",
        ]
        for it in items:
            d.text((110, y), "☐", font=font(SANS, 34), fill=GREEN)
            lines = wrap_text(d, it, font(SERIF, 34), W - 300)
            for j, ln in enumerate(lines):
                d.text((170, y + j * 44), ln, font=font(SERIF, 34), fill=INK)
            y += max(56, len(lines) * 44 + 14)
    elif kind == "schedule":
        centered(d, W / 2, y, "Run the Evening: A Sample Schedule", font(SERIF_B, 52), GREEN)
        y += 90
        d.rectangle([W / 2 - 140, y, W / 2 + 140, y + 4], fill=RED)
        y += 40
        rows = [
            ("6:30", "Doors open — welcome drinks and arrival snacks"),
            ("7:00", "Guests settle; quick introductions"),
            ("7:15", "Orientation for beginners; build the wall"),
            ("7:30", "First hand begins"),
            ("8:30", "Midway break — food, drinks, photo, rotation"),
            ("9:00", "Second half of play"),
            ("10:15", "Last hand; announce the next date"),
            ("10:30", "Goodbyes; begin tidy-up"),
        ]
        for t, what in rows:
            d.text((110, y), t, font=font(SANS_B, 34), fill=RED)
            d.text((260, y), what, font=font(SERIF, 34), fill=INK)
            y += 64
        y += 20
        note = "Keep the end time. A night that ends on time is a night people come back to."
        for ln in wrap_text(d, note, font(SERIF_I, 32), max_w - 20):
            d.text((110, y), ln, font=font(SERIF_I, 32), fill=MUTED)
            y += 44

    # footer
    d.line([90, H - 120, W - 90, H - 120], fill=STONE, width=2)
    d.text((90, H - 95), "The Mahjong Night Host", font=font(SANS, 24), fill=MUTED)
    out = os.path.join(ASSETS, out_name)
    img.save(out, "PNG")
    print("Sample written:", out)
    return out


if __name__ == "__main__":
    draw_cover()
    draw_sample_page("chapter", "sample_chapter.png")
    draw_sample_page("checklist", "sample_checklist.png")
    draw_sample_page("schedule", "sample_schedule.png")
