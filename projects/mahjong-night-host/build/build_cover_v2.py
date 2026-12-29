#!/usr/bin/env python3
"""KDP cover v2 — detailed editorial design per spec.

Flat vertical 2D front cover, 6x9 proportions (1600x2400).
Deep forest green header + bottom trim, crimson rules, gold-cream header text,
textured ivory field, three illustrated American mahjong tiles with bamboo-back
edges and drop shadows, italic tagline, small-caps author line.
All artwork is original vector-style drawing (no copied images).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from lib import RGB, META

OUT = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")), "output", "KDP_COVER.jpg")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

IVORY = RGB["ivory"]
GREEN = RGB["green"]          # deep forest green
GREEN_DARK = RGB["green_dark"]
GREEN_MID = RGB["green_mid"]
RED = RGB["red"]              # crimson
INK = RGB["ink"]
GOLD = (216, 196, 138)        # gold-cream
BAMBOO = (58, 110, 82)        # bamboo green (tile backs)
BAMBOO_D = (42, 84, 62)
BLUE = (43, 76, 155)          # corner "9"
TILE_IVORY = (250, 246, 236)
TILE_EDGE = (214, 205, 188)
GOLD_D = (178, 148, 66)

W, H = 1600, 2400  # exact 6:9 ratio


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(d, text, fnt):
    b = d.textbbox((0, 0), text, font=fnt)
    return b[2] - b[0]


def centered(d, cx, y, text, fnt, fill):
    d.text((cx - text_w(d, text, fnt) / 2, y), text, font=fnt, fill=fill)
    b = d.textbbox((0, 0), text, font=fnt)
    return b[3] - b[1]


def tracked(d, cx, y, text, fnt, fill, tracking=6):
    """Centered text with letter-spacing."""
    widths = [text_w(d, ch, fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking
    b = d.textbbox((0, 0), text, font=fnt)
    return b[3] - b[1]


def italic_text(img, cx, y, text, fnt, fill, shear=0.22):
    """Render text on a transparent layer and shear it to fake an italic."""
    tmp = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    tw = text_w(td, text, fnt)
    td.text((cx - tw / 2, 20), text, font=fnt, fill=fill + (255,))
    # shear: x' = x + shear * (H - y)  -> use AFFINE inverse mapping
    tmp = tmp.transform((W, 200), Image.AFFINE,
                        (1, 0, -shear * 100, 0, 1, 0), resample=Image.BICUBIC)
    img.paste(tmp, (0, int(y) - 20), tmp)


# ---------------------------------------------------------------------------
# Tile artwork
# ---------------------------------------------------------------------------
def draw_wheel(d, cx, cy, r, main, accent):
    """Ornate circular wheel: rings + 8 spokes + hub."""
    cx, cy, r = int(cx), int(cy), int(r)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=main, width=max(3, r // 8))
    d.ellipse([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78],
              outline=accent, width=max(2, r // 12))
    for i in range(8):
        a = math.radians(i * 45)
        x0 = cx + math.cos(a) * r * 0.30
        y0 = cy + math.sin(a) * r * 0.30
        x1 = cx + math.cos(a) * r * 0.72
        y1 = cy + math.sin(a) * r * 0.72
        d.line([x0, y0, x1, y1], fill=main, width=max(2, r // 14))
    d.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22],
              fill=accent, outline=main, width=2)
    d.ellipse([cx - r * 0.08, cy - r * 0.08, cx + r * 0.08, cy + r * 0.08], fill=main)


def draw_peacock(d, cx, cy, s):
    """Stylized peacock/bird for the 1 Bam, in green + red + gold."""
    green, red, gold = GREEN_MID, RED, GOLD_D
    # tail feathers fanning up-left
    for ang, ln in [(-150, 1.05), (-125, 1.15), (-100, 1.2), (-75, 1.15), (-50, 1.05)]:
        a = math.radians(ang)
        x1 = cx + math.cos(a) * 60 * s * ln
        y1 = cy + 40 * s + math.sin(a) * 60 * s * ln
        d.line([cx, cy + 40 * s, x1, y1], fill=green, width=max(3, int(5 * s)))
        # eye spot
        ex, ey = x1 + math.cos(a) * 26 * s, y1 + math.sin(a) * 26 * s
        r = 20 * s
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=green)
        d.ellipse([ex - r * 0.72, ey - r * 0.72, ex + r * 0.72, ey + r * 0.72], fill=red)
        d.ellipse([ex - r * 0.45, ey - r * 0.45, ex + r * 0.45, ey + r * 0.45], fill=gold)
        d.ellipse([ex - r * 0.2, ey - r * 0.2, ex + r * 0.2, ey + r * 0.2], fill=TILE_IVORY)
    # body
    d.ellipse([cx - 52 * s, cy - 10 * s, cx + 52 * s, cy + 78 * s], fill=green)
    d.ellipse([cx - 40 * s, cy + 4 * s, cx + 40 * s, cy + 66 * s], fill=GREEN)
    # neck + head
    d.line([cx + 30 * s, cy + 10 * s, cx + 62 * s, cy - 52 * s], fill=green, width=int(16 * s))
    hx, hy = cx + 66 * s, cy - 62 * s
    d.ellipse([hx - 20 * s, hy - 20 * s, hx + 20 * s, hy + 20 * s], fill=green)
    # crest
    for dx in (-10, 0, 10):
        d.line([hx + dx * s, hy - 16 * s, hx + dx * s, hy - 34 * s], fill=red, width=int(4 * s))
        d.ellipse([hx + dx * s - 4 * s, hy - 40 * s, hx + dx * s + 4 * s, hy - 32 * s], fill=red)
    # beak + eye
    d.polygon([(hx + 16 * s, hy - 4 * s), (hx + 34 * s, hy + 2 * s), (hx + 16 * s, hy + 8 * s)], fill=gold)
    d.ellipse([hx + 2 * s, hy - 8 * s, hx + 10 * s, hy], fill=TILE_IVORY)
    # wing accent
    d.arc([cx - 34 * s, cy + 6 * s, cx + 34 * s, cy + 62 * s], 20, 160, fill=gold, width=int(4 * s))


def draw_wan(d, cx, cy, s):
    """Stylized red 萬 (wan) character built from strokes (no CJK font needed)."""
    red = RED
    w = int(13 * s)
    # top horizontal
    d.line([cx - 78 * s, cy - 84 * s, cx + 78 * s, cy - 84 * s], fill=red, width=w)
    # vertical
    d.line([cx, cy - 84 * s, cx, cy + 84 * s], fill=red, width=w)
    # middle horizontal
    d.line([cx - 78 * s, cy - 8 * s, cx + 78 * s, cy - 8 * s], fill=red, width=w)
    # left falling stroke
    d.line([cx - 78 * s, cy - 8 * s, cx - 104 * s, cy + 84 * s], fill=red, width=w)
    # right falling stroke
    d.line([cx + 78 * s, cy - 8 * s, cx + 104 * s, cy + 84 * s], fill=red, width=w)
    # small horizontal ticks on the falls (traditional detail)
    d.line([cx - 96 * s, cy + 42 * s, cx - 64 * s, cy + 42 * s], fill=red, width=int(8 * s))
    d.line([cx + 64 * s, cy + 42 * s, cx + 96 * s, cy + 42 * s], fill=red, width=int(8 * s))


def draw_tile(img, cx, cy, tw, th, corner_num, corner_color, art):
    """Draw one tile: shadow, bamboo-back edge, ivory front, corner number, art."""
    # drop shadow layer
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([cx - tw / 2 + 12, cy - th / 2 + 18, cx + tw / 2 + 12, cy + th / 2 + 18],
                         radius=int(tw * 0.10), fill=(30, 35, 30, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    img.paste(sh, (0, 0), sh)

    d = ImageDraw.Draw(img)
    r = int(tw * 0.10)
    # bamboo back edge (offset green slab peeking right/bottom)
    d.rounded_rectangle([cx - tw / 2 + 14, cy - th / 2 + 14, cx + tw / 2 + 14, cy + th / 2 + 14],
                        radius=r, fill=BAMBOO_D)
    d.rounded_rectangle([cx - tw / 2 + 10, cy - th / 2 + 10, cx + tw / 2 + 10, cy + th / 2 + 10],
                        radius=r, fill=BAMBOO)
    # bamboo segment lines on the visible edge
    for i in range(1, 5):
        yy = cy - th / 2 + 10 + (th - 20) * i / 5
        d.line([cx + tw / 2 - 2, yy, cx + tw / 2 + 10, yy], fill=BAMBOO_D, width=2)

    # ivory front with subtle top-light gradient
    x0, y0, x1, y1 = cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2
    for i in range(int(th)):
        t = i / th
        col = tuple(int(TILE_IVORY[k] + (244 - TILE_IVORY[k]) * t) for k in range(3))
        d.line([x0, y0 + i, x1, y0 + i], fill=col)
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, outline=TILE_EDGE, width=3)
    # inner pinstripe
    p = int(tw * 0.07)
    d.rounded_rectangle([x0 + p, y0 + p, x1 - p, y1 - p], radius=max(6, r // 2),
                        outline=(196, 186, 166), width=2)

    # corner number
    nf = font(SERIF_B, int(tw * 0.16))
    d.text((x0 + p + 10, y0 + p + 4), corner_num, font=nf, fill=corner_color)

    # artwork
    s = tw / 300.0
    if art == "bam":
        draw_peacock(d, cx, cy + 10, s)
    elif art == "dot":
        positions = [(-0.28, -0.22), (0.28, -0.22), (0, 0.02), (-0.28, 0.26), (0.28, 0.26)]
        cols = [(RED, GREEN_MID), (GREEN_MID, RED), (RED, GREEN_MID), (GREEN_MID, RED), (RED, GREEN_MID)]
        for (fx, fy), (m, a) in zip(positions, cols):
            draw_wheel(d, cx + fx * tw, cy + fy * th * 0.82, tw * 0.115, m, a)
    elif art == "crak":
        draw_wan(d, cx, cy + 6, s)


# ---------------------------------------------------------------------------
# Cover assembly
# ---------------------------------------------------------------------------
def build():
    img = Image.new("RGB", (W, H), IVORY)
    # paper texture: subtle noise blended in
    noise = Image.effect_noise((W, H), 28).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.045)
    d = ImageDraw.Draw(img)

    # --- top header bar ---
    d.rectangle([0, 0, W, 250], fill=GREEN)
    d.rectangle([0, 250, W, 262], fill=RED)
    tracked(d, W / 2, 96, "A PRACTICAL GUIDE TO AMERICAN MAHJONG",
            font(SANS_B, 40), GOLD, tracking=5)

    # --- title ---
    y = 360
    y += centered(d, W / 2, y, "The Mahjong", font(SERIF_B, 168), GREEN) + 6
    y += centered(d, W / 2, y, "Night Host", font(SERIF_B, 168), GREEN) + 34

    # --- subtitle (wrapped, dark green serif) ---
    sub = "How to Plan, Set Up, and Host a Fun, Beautiful, Beginner-Friendly Mahjong Night"
    sf = font(SERIF, 50)
    words, lines, line = sub.split(), [], ""
    for w_ in words:
        test = (line + " " + w_).strip()
        if text_w(d, test, sf) > W - 260:
            lines.append(line); line = w_
        else:
            line = test
    if line:
        lines.append(line)
    for ln in lines:
        y += centered(d, W / 2, y, ln, sf, GREEN_DARK) + 10
    y += 30

    # --- tiles ---
    tw, th = 380, 520
    gap = 70
    total = 3 * tw + 2 * gap
    x = (W - total) / 2
    cy = y + th / 2 + 60
    tiles = [("1", GREEN, "bam"), ("5", GREEN, "dot"), ("9", BLUE, "crak")]
    for i, (num, ncol, art) in enumerate(tiles):
        cx = x + tw / 2 + i * (tw + gap)
        draw_tile(img, cx, cy, tw, th, num, ncol, art)
    d = ImageDraw.Draw(img)  # refresh after pasting layers

    # --- tagline (italic serif) ---
    tag_y = cy + th / 2 + 70
    italic_text(img, W / 2, tag_y, "Plan it. Set it up. Play it.", font(SERIF, 46), GREEN_MID)

    # --- bottom author block ---
    d = ImageDraw.Draw(img)
    by_y = H - 300
    tracked(d, W / 2, by_y, "BY " + META["author"].upper(), font(SANS_B, 34), GREEN, tracking=8)
    d.rectangle([W / 2 - 200, by_y + 66, W / 2 + 200, by_y + 72], fill=RED)
    # bottom trim border
    d.rectangle([0, H - 120, W, H], fill=GREEN)
    d.rectangle([0, H - 132, W, H - 120], fill=RED)

    img.save(OUT, "JPEG", quality=95)
    print("Cover v2 written:", OUT, img.size)


if __name__ == "__main__":
    build()
