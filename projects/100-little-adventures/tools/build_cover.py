#!/usr/bin/env python3
"""Compose front and back cover PNGs for 100 Little Adventures (DigiNest).

Outputs:
  output/100_Little_Adventures_Cover.png        (1810x2560 front cover, exact A4 ratio)
  output/100_Little_Adventures_Back_Cover.png   (1810x2560 back cover)
  assets/art/front_embed.jpg / back_embed.jpg   (JPEG cache for PDF embedding)

Note: Urdu is shaped with arabic_reshaper + python-bidi and set in Noto Naskh
Arabic, which carries the full set of Arabic presentation-form glyphs. Noto
Nastaliq Urdu does not (only 24 presentation glyphs), so it cannot be used with
the reshaper pipeline when OpenType shaping (raqm/harfbuzz) is unavailable.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from bidi.algorithm import get_display
import arabic_reshaper

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets" / "art"
FONTS = ROOT / "assets" / "fonts"
STATIC = FONTS / "static"
OUT = ROOT / "output"
CACHE = ROOT / "assets" / "art"

W, H = 1810, 2560
NAVY = (14, 24, 46)
GOLD = (246, 199, 92)
CREAM = (255, 243, 214)
WHITE = (255, 255, 255)


def ensure_static():
    """Create static instances of variable fonts once (for Pillow/reportlab)."""
    from fontTools.ttLib import TTFont as FT
    from fontTools.varLib import instancer
    STATIC.mkdir(exist_ok=True)
    jobs = [
        (FONTS / "Fredoka.ttf", {"wght": 600, "wdth": 100}, STATIC / "Fredoka-SemiBold.ttf"),
        (FONTS / "Fredoka.ttf", {"wght": 500, "wdth": 100}, STATIC / "Fredoka-Medium.ttf"),
        (FONTS / "Nunito.ttf", {"wght": 400}, STATIC / "Nunito-Regular.ttf"),
        (FONTS / "Nunito.ttf", {"wght": 700}, STATIC / "Nunito-Bold.ttf"),
        (FONTS / "Nunito.ttf", {"wght": 800}, STATIC / "Nunito-ExtraBold.ttf"),
        (FONTS / "Nunito-Italic.ttf", {"wght": 400}, STATIC / "Nunito-Italic.ttf"),
    ]
    for src, axes, dst in jobs:
        if not dst.exists():
            f = FT(src)
            instancer.instantiateVariableFont(f, axes, inplace=True)
            f.save(dst)


def F(name, size):
    p = STATIC / name
    if not p.exists():
        p = FONTS / name
    return ImageFont.truetype(str(p), size)


def ur(text):
    return get_display(arabic_reshaper.reshape(text))


def fit(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - w) // 2
    y = (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def vgrad(w, h, y0, y1, a0, a1, color):
    """Vertical gradient RGBA layer: alpha a0 at y0 fading to a1 at y1."""
    g = Image.new("L", (1, h), 0)
    px = g.load()
    for y in range(h):
        if y <= y0:
            a = a0
        elif y >= y1:
            a = a1
        else:
            t = (y - y0) / max(1, (y1 - y0))
            a = a0 + (a1 - a0) * t
        px[0, y] = int(max(0, min(255, a)))
    g = g.resize((w, h))
    layer = Image.new("RGBA", (w, h), color + (255,))
    layer.putalpha(g)
    return layer


def wrap(draw, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def spaced(text, n=4):
    return (" " * n).join(list(text))


def shadow_text(draw, pos, text, f, fill, anchor="la", stroke=0, stroke_fill=(0, 0, 0), off=4, shadow=(5, 10, 25)):
    x, y = pos
    draw.text((x + off, y + off), text, font=f, fill=shadow + (160,), anchor=anchor)
    draw.text((x, y), text, font=f, fill=fill, anchor=anchor,
              stroke_width=stroke, stroke_fill=stroke_fill)


def diamond(draw, cx, cy, r, fill):
    draw.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=fill)


def rule(draw, x0, x1, y, color, width=3):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def build_front():
    art = fit(Image.open(ART / "front_art.png").convert("RGB"), W, H).convert("RGBA")
    # readability scrims: darken top band (title zone) and bottom strip (badge zone)
    art.alpha_composite(vgrad(W, H, 0, 1300, 150, 0, NAVY))
    art.alpha_composite(vgrad(W, H, 2200, 2560, 0, 170, NAVY))
    d = ImageDraw.Draw(art)
    cx = W // 2

    # --- publisher brand (top) ---
    brand = spaced("DIGINEST", 5)
    bf = F("Nunito-ExtraBold.ttf", 36)
    bw = d.textlength(brand, font=bf)
    shadow_text(d, (cx - bw / 2, 108), brand, bf, GOLD, stroke=1, stroke_fill=NAVY, off=2)
    rule(d, cx - bw / 2 - 150, cx - bw / 2 - 30, 130, GOLD, 2)
    rule(d, cx + bw / 2 + 30, cx + bw / 2 + 150, 130, GOLD, 2)

    # --- main title ---
    f100 = F("Fredoka-SemiBold.ttf", 330)
    shadow_text(d, (cx, 470), "100", f100, WHITE, anchor="mm", stroke=12, stroke_fill=NAVY, off=8)
    fl1 = F("Fredoka-SemiBold.ttf", 128)
    shadow_text(d, (cx, 710), "LITTLE", fl1, WHITE, anchor="mm", stroke=8, stroke_fill=NAVY, off=6)
    fl2 = F("Fredoka-SemiBold.ttf", 118)
    shadow_text(d, (cx, 845), "ADVENTURES", fl2, WHITE, anchor="mm", stroke=8, stroke_fill=NAVY, off=6)

    # --- divider with diamond ---
    y = 975
    rule(d, cx - 330, cx - 40, y, GOLD, 4)
    rule(d, cx + 40, cx + 330, y, GOLD, 4)
    diamond(d, cx, y, 16, GOLD)

    # --- subtitle ---
    sub = "100 Original Stories of Adventure, Mystery, Imagination, Courage & Discovery"
    sf = F("Nunito-Italic.ttf", 46)
    lines = wrap(d, sub, sf, 1160)
    yy = 1030
    for ln in lines:
        w_ = d.textlength(ln, font=sf)
        shadow_text(d, (cx - w_ / 2, yy), ln, sf, CREAM, off=2)
        yy += 66

    # --- Urdu title ---
    utf = F("NotoNaskhArabic.ttf", 96)
    ut = ur("سو چھوٹی مہم جوئیاں")
    shadow_text(d, (cx, 1330), ut, utf, GOLD, anchor="mm", stroke=2, stroke_fill=NAVY, off=4)
    usf = F("NotoNaskhArabic.ttf", 40)
    us = ur("انگریزی اور اردو زبان میں مکمل کہانیاں")
    shadow_text(d, (cx, 1500), us, usf, CREAM, anchor="mm", off=2)

    # --- bottom badge ---
    bw_, bh_ = 1000, 150
    bx0, by0 = cx - bw_ // 2, 2360
    d.rounded_rectangle([bx0, by0, bx0 + bw_, by0 + bh_], radius=30, fill=NAVY + (215,), outline=GOLD + (255,), width=3)
    t1 = "DIGINEST  ·  DIGITAL EDITION"
    f1 = F("Nunito-ExtraBold.ttf", 34)
    d.text((cx, by0 + 45), t1, font=f1, fill=GOLD, anchor="mm")
    t2 = "100 Stories  ·  Ages 6–16  ·  English–Urdu"
    f2 = F("Nunito-Bold.ttf", 32)
    d.text((cx, by0 + 102), t2, font=f2, fill=WHITE, anchor="mm")

    out = art.convert("RGB")
    OUT.mkdir(exist_ok=True)
    out.save(OUT / "100_Little_Adventures_Cover.png", optimize=True)
    out.save(CACHE / "front_embed.jpg", quality=88)
    print("front cover saved")


def build_back():
    art = fit(Image.open(ART / "back_art.png").convert("RGB"), W, H).convert("RGBA")
    d = ImageDraw.Draw(art)
    cx = W // 2

    # --- top panel: hook + pitch (drawn before compositing so text lands on panel) ---
    p = Image.new("RGBA", (1300, 950), NAVY + (150,))
    pr = ImageDraw.Draw(p)
    pc = 650  # panel-relative centre
    dy = 210
    hf = F("Fredoka-SemiBold.ttf", 66)
    for ln in ["A HUNDRED DOORS.", "A HUNDRED WORLDS."]:
        w_ = pr.textlength(ln, font=hf)
        shadow_text(pr, (pc - w_ / 2, dy), ln, hf, GOLD, off=3)
        dy += 92

    body = ("Race to solve the mystery of the seven keys. Fly with a dragon who is afraid "
            "of fire. Build a garden on the Moon. Discover the quiet courage of ordinary "
            "children doing extraordinary things. Every story is told twice — once in "
            "English, once in Urdu — so young readers can learn, compare, and fall in "
            "love with both languages.")
    bf = F("Nunito-Regular.ttf", 38)
    yy = 440
    for ln in wrap(pr, body, bf, 1180):
        w_ = pr.textlength(ln, font=bf)
        pr.text((pc - w_ / 2, yy), ln, font=bf, fill=WHITE)
        yy += 54
    yy += 16
    rule(pr, pc - 260, pc + 260, yy, GOLD, 3)
    yy += 34
    ef = F("Nunito-ExtraBold.ttf", 44)
    t = "EVERY STORY IN ENGLISH & URDU"
    pr.text((pc, yy), t, font=ef, fill=GOLD, anchor="mm")
    yy += 90
    uf = F("NotoNaskhArabic.ttf", 44)
    pr.text((pc, yy), ur("ہر کہانی انگریزی اور اردو دونوں میں — مکمل، ادھوری نہیں"), font=uf, fill=CREAM, anchor="mm")
    art.alpha_composite(p, (cx - 650, 110))

    # --- middle panel: feature list ---
    p2 = Image.new("RGBA", (1300, 760), NAVY + (145,))
    art.alpha_composite(p2, (cx - 650, 1440))
    d2 = ImageDraw.Draw(art)
    d2.rounded_rectangle([cx - 650, 1440, cx + 650, 2200], radius=26, outline=GOLD + (220,), width=3)
    hf2 = F("Fredoka-SemiBold.ttf", 52)
    d2.text((cx, 1516), "INSIDE THIS BOOK", font=hf2, fill=GOLD, anchor="mm")
    feats = [
        "100 original, complete stories in 12 themed collections",
        "Every story in both English and natural, fluent Urdu",
        "3 comprehension questions, 1 reflection prompt and 1 creative activity per story",
        "5 reading levels, from ages 6 to 16",
        "Reading tracker, vocabulary glossary and parent & educator guide",
        "Beautifully formatted for screen reading and printing",
    ]
    ff = F("Nunito-Regular.ttf", 36)
    yy = 1600
    for feat in feats:
        for j, ln in enumerate(wrap(d2, feat, ff, 1080)):
            if j == 0:
                d2.text((cx - 560, yy), "•", font=F("Nunito-Bold.ttf", 40), fill=GOLD)
            d2.text((cx - 510, yy), ln, font=ff, fill=WHITE)
            yy += 50
        yy += 12

    # --- Urdu feature strip ---
    uff = F("NotoNaskhArabic.ttf", 44)
    strip = ur("۱۲ موضوعی حصے ، ۵ درجے قارئین ، ۳۰۰ سے زائد سوالات اور سرگرمیاں")
    art.alpha_composite(vgrad(W, H, 2230, 2330, 120, 0, NAVY))
    d3 = ImageDraw.Draw(art)
    d3.text((cx, 2290), strip, font=uff, fill=CREAM, anchor="mm")

    # --- footer brand ---
    bf2 = F("Nunito-ExtraBold.ttf", 46)
    d3.text((cx, 2372), spaced("DIGINEST", 6), font=bf2, fill=GOLD, anchor="mm")
    tf = F("Nunito-Italic.ttf", 34)
    d3.text((cx, 2438), "Stories that open young minds.", font=tf, fill=WHITE, anchor="mm")
    af = F("Nunito-Bold.ttf", 28)
    d3.text((cx, 2494), "Ages 6–16  ·  Bilingual English–Urdu  ·  Digital Edition", font=af, fill=CREAM, anchor="mm")

    out = art.convert("RGB")
    out.save(OUT / "100_Little_Adventures_Back_Cover.png", optimize=True)
    out.save(CACHE / "back_embed.jpg", quality=88)
    print("back cover saved")


if __name__ == "__main__":
    ensure_static()
    OUT.mkdir(exist_ok=True)
    build_front()
    build_back()
