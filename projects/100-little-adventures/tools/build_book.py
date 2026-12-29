#!/usr/bin/env python3
"""Build 100_Little_Adventures_Bilingual.pdf (reportlab, A4).

Full book: cover, front matter, bilingual TOC, 12 themed parts with section
dividers, 100 bilingual stories with questions/reflection/activity boxes,
glossary, reading tracker, closing matter, back cover. Urdu is shaped with
arabic_reshaper + python-bidi and set in Noto Naskh Arabic (per-line bidi).

Uses BaseDocTemplate.multiBuild so the TableOfContents resolves in 2–3 passes;
per-pass duplicate outline entries are suppressed via a seen-keys set.
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

import arabic_reshaper
from bidi.algorithm import get_display

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, PageBreak, Flowable, Table, TableStyle,
                                NextPageTemplate, CondPageBreak, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
STATIC = FONTS / "static"
ART = ROOT / "assets" / "art"
OUT = ROOT / "output"
DATA = ROOT / "content" / "stories.json"

PAGE_W, PAGE_H = A4
M_L, M_R, M_T, M_B = 58, 58, 64, 62
FRAME_W = PAGE_W - M_L - M_R
FRAME_H = PAGE_H - M_T - M_B

INK = colors.HexColor("#253044")
NAVY = colors.HexColor("#16233B")
GRAY = colors.HexColor("#6C7480")
LGRAY = colors.HexColor("#9AA2AC")
GOLD = colors.HexColor("#D9A430")
CREAM = colors.HexColor("#FFF6E3")

CAT_COLOR = {
    "ADV": "#E8792E", "MYS": "#6B5CA5", "SCI": "#2F8FAE", "FAN": "#9B5DBB",
    "FRI": "#3FA66F", "COU": "#D14B4B", "NAT": "#6FA34B", "HIS": "#B08034",
    "ENV": "#359E8F", "LEA": "#4A6FB5", "HUM": "#E36B8E", "INS": "#D9A430",
}

PART_INFO = [
    ("ADV", "Exciting Adventures and Exploration", "1–10"),
    ("MYS", "Mysteries, Secrets and Puzzles", "11–20"),
    ("SCI", "Science Fiction, Robots and Future Technology", "21–28"),
    ("FAN", "Fantasy, Magic and Imaginary Worlds", "29–38"),
    ("FRI", "Friendship, Family and Relationships", "39–48"),
    ("COU", "Courage, Challenges and Resilience", "49–57"),
    ("NAT", "Science, Nature and Discovery", "58–66"),
    ("HIS", "Historical and Cultural Adventures", "67–74"),
    ("ENV", "Environmental Problems and Solutions", "75–81"),
    ("LEA", "Leadership, Responsibility and Difficult Choices", "82–88"),
    ("HUM", "Humor, Cleverness and Unexpected Situations", "89–95"),
    ("INS", "Inspiring Real-Life-Style Fiction and Personal Growth", "96–100"),
]

PART_TAG_EN = {
    "ADV": "Pack your courage — the map is only the beginning.",
    "MYS": "Every secret leaves a trail for those who look closely.",
    "SCI": "The future is a machine that dreams built first.",
    "FAN": "Close your eyes halfway — that is where the magic lives.",
    "FRI": "The bravest journeys often end at a friend's door.",
    "COU": "Fear is a door; courage is the hand that opens it.",
    "NAT": "The world whispers its secrets to anyone who will listen.",
    "HIS": "History is a letter the past wrote to your future.",
    "ENV": "Small hands, planting today, grow tomorrow's forests.",
    "LEA": "A leader is simply the one who listens first.",
    "HUM": "Laugh first — the puzzle solves itself faster.",
    "INS": "Every ordinary child is an unfinished extraordinary story.",
}
PART_TAG_UR = {
    "ADV": "اپنا حوصلہ ساتھ لو — نقشہ تو بس آغاز ہے۔",
    "MYS": "ہر راز اپنے نشان چھوڑ جاتی ہے، کسی کے لیے جو غور سے دیکھے۔",
    "SCI": "مستقبل ایک ایسی مشین ہے جسے پہلے خوابوں نے بنایا۔",
    "FAN": "آنکھیں آدھی بند کرو — جادو وہیں رہتا ہے۔",
    "FRI": "سب سے بہادر سفر اکثر ایک دوست کے دروازے پر ختم ہوتے ہیں۔",
    "COU": "خوف ایک دروازہ ہے؛ حوصلہ وہ ہاتھ ہے جو اسے کھولتا ہے۔",
    "NAT": "دنیا اپنے راز ہر اس سے کہتی ہے جو سننا چاہے۔",
    "HIS": "تاریخ ایک خط ہے جو ماضی نے تمہارے مستقبل کو لکھا۔",
    "ENV": "ننھے ہاتھ جو آج بوتے ہیں، کل کے جنگل اگاتے ہیں۔",
    "LEA": "قائد وہ ہے جو سب سے پہلے سنتا ہے۔",
    "HUM": "پہلے ہنسیں — پہیلی خود تیزی سے حل ہو جاتی ہے۔",
    "INS": "ہر عام بچہ ایک ادھوری غیر معمولی کہانی ہے۔",
}

_reshaper = arabic_reshaper.ArabicReshaper()


def shape(text):
    return get_display(_reshaper.reshape(text))


def esc(t):
    return escape(t)


def ur_wrap(text, font, size, maxw):
    """Break logical Urdu text into fitted display-order lines (per-line bidi)."""
    lines = []
    for logical in text.split("\n"):
        words = logical.split()
        cur = []
        for w in words:
            trial = " ".join(cur + [w])
            if stringWidth(shape(trial), font, size) <= maxw or not cur:
                cur.append(w)
            else:
                lines.append(shape(" ".join(cur)))
                cur = [w]
        if cur:
            lines.append(shape(" ".join(cur)))
    return lines


def ur_wrap_pairs(texts, size, maxw):
    """[logical_text, ...] -> [[display_lines, ...], ...] (one entry per text)."""
    return [ur_wrap(t, "Naskh", size, maxw) if t else [] for t in texts]


def ur_para(text, size=13, leading=None, color=INK, align=TA_RIGHT, maxw=FRAME_W,
            space_after=6, font="Naskh"):
    leading = leading or size * 1.85
    lines = ur_wrap(text, font, size, maxw)
    st = ParagraphStyle("ur", fontName=font, fontSize=size, leading=leading,
                        alignment=align, textColor=color, spaceAfter=space_after)
    return Paragraph("<br/>".join(esc(l) for l in lines), st)


def ur_inline(text, size=12, color=INK, align=TA_CENTER, font="Naskh", leading=None):
    st = ParagraphStyle("uri", fontName=font, fontSize=size,
                        leading=leading or size * 1.8, alignment=align, textColor=color)
    return Paragraph(esc(shape(text)), st)


# ---------------- styles ----------------
S = {}
def build_styles():
    S["h_cover_spacer"] = ParagraphStyle("x", fontSize=1, leading=1)
    S["eyebrow"] = ParagraphStyle("eyebrow", fontName="Nunito-XB", fontSize=11,
                                  leading=15, alignment=TA_CENTER, textColor=GOLD,
                                  spaceAfter=6)
    S["title_big"] = ParagraphStyle("title_big", fontName="Fredoka-SB", fontSize=34,
                                    leading=40, alignment=TA_CENTER, textColor=NAVY)
    S["subtitle"] = ParagraphStyle("subtitle", fontName="Nunito-I", fontSize=12.5,
                                   leading=18, alignment=TA_CENTER, textColor=GRAY)
    S["front_body"] = ParagraphStyle("front_body", fontName="Nunito", fontSize=10.5,
                                     leading=16.5, alignment=TA_JUSTIFY, textColor=INK,
                                     spaceAfter=8)
    S["front_body_c"] = ParagraphStyle("front_body_c", parent=S["front_body"],
                                       alignment=TA_CENTER)
    S["small_gray"] = ParagraphStyle("small_gray", fontName="Nunito", fontSize=8.5,
                                     leading=13, alignment=TA_LEFT, textColor=GRAY,
                                     spaceAfter=5)
    S["dedication"] = ParagraphStyle("dedication", fontName="Nunito-I", fontSize=13,
                                     leading=21, alignment=TA_CENTER, textColor=INK)
    S["h2"] = ParagraphStyle("h2", fontName="Fredoka-SB", fontSize=17, leading=22,
                             alignment=TA_CENTER, textColor=NAVY, spaceAfter=10)
    S["h3"] = ParagraphStyle("h3", fontName="Fredoka-SB", fontSize=12.5, leading=17,
                             alignment=TA_LEFT, textColor=NAVY, spaceBefore=10,
                             spaceAfter=4)
    S["bullet"] = ParagraphStyle("bullet", parent=S["front_body"], leftIndent=14,
                                 bulletIndent=2, spaceAfter=4)
    S["toc_h"] = ParagraphStyle("toc_h", fontName="Fredoka-SB", fontSize=22,
                                leading=28, alignment=TA_CENTER, textColor=NAVY,
                                spaceAfter=14)
    S["tracker_h"] = ParagraphStyle("tracker_h", parent=S["h2"])
    S["gloss_head"] = ParagraphStyle("gloss_head", fontName="Nunito-XB", fontSize=9.5,
                                     leading=13, textColor=colors.white)
    S["gloss_word"] = ParagraphStyle("gloss_word", fontName="Nunito-XB", fontSize=9.5,
                                     leading=13, textColor=NAVY)
    S["gloss_def"] = ParagraphStyle("gloss_def", fontName="Nunito", fontSize=9,
                                    leading=13, textColor=INK)
    S["end_body"] = ParagraphStyle("end_body", parent=S["front_body"], fontSize=11,
                                   leading=17.5)


def register_fonts():
    jobs = [
        ("Fredoka-SB", STATIC / "Fredoka-SemiBold.ttf"),
        ("Fredoka-Med", STATIC / "Fredoka-Medium.ttf"),
        ("Nunito", STATIC / "Nunito-Regular.ttf"),
        ("Nunito-Bold", STATIC / "Nunito-Bold.ttf"),
        ("Nunito-XB", STATIC / "Nunito-ExtraBold.ttf"),
        ("Nunito-I", STATIC / "Nunito-Italic.ttf"),
        ("Naskh", FONTS / "NotoNaskhArabic.ttf"),
        ("DejaVu", FONTS / "DejaVuSans.ttf"),
        ("DejaVu-Bold", FONTS / "DejaVuSans-Bold.ttf"),
    ]
    for name, path in jobs:
        pdfmetrics.registerFont(TTFont(name, str(path)))
    pdfmetrics.registerFontFamily("Nunito", normal="Nunito", bold="Nunito-Bold",
                                  italic="Nunito-I", boldItalic="Nunito-Bold")


def lighten(hexstr, f=0.86):
    c = colors.HexColor(hexstr)
    return colors.Color(c.red + (1 - c.red) * f, c.green + (1 - c.green) * f,
                        c.blue + (1 - c.blue) * f)


def darken(hexstr, f=0.35):
    c = colors.HexColor(hexstr)
    return colors.Color(c.red * (1 - f), c.green * (1 - f), c.blue * (1 - f))


# ---------------- flowables ----------------
class DiamondRule(Flowable):
    """Ornament: line — diamond — line."""
    def __init__(self, width=200, color=GOLD, height=14):
        super().__init__()
        self.width_, self.color_, self.h = width, color, height

    def wrap(self, aw, ah):
        self.aw = aw
        return (aw, self.h)

    def draw(self):
        c = self.canv
        cx = self.aw / 2
        y = self.h / 2
        c.setStrokeColor(self.color_)
        c.setLineWidth(1)
        c.line(cx - self.width_ / 2, y, cx - 9, y)
        c.line(cx + 9, y, cx + self.width_ / 2, y)
        c.setFillColor(self.color_)
        r = 4.5
        c.saveState()
        c.translate(cx, y)
        c.rotate(45)
        c.rect(-r, -r, 2 * r, 2 * r, stroke=0, fill=1)
        c.restoreState()


class TOCAnchor(Flowable):
    """Invisible marker carrying TOC/outline metadata."""
    def __init__(self, level, text, outline=None):
        super().__init__()
        self.level, self.text = level, text
        self.outline = outline or text
        self.width = self.height = 0

    def wrap(self, aw, ah):
        return (0, 0)

    def draw(self):
        pass


class SectionDivider(Flowable):
    def __init__(self, part_no, code, name, story_range, frame_h):
        super().__init__()
        self.pn, self.code, self.name, self.rng = part_no, code, name, story_range
        self.h = frame_h
        self.color = CAT_COLOR[code]

    def wrap(self, aw, ah):
        self.aw = aw
        return (aw, self.h)

    def _wrap_lines(self, text, font, size, maxw):
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if stringWidth(t, font, size) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def draw(self):
        c = self.canv
        CURRENT_LABEL[0] = f"PART {self.pn} — {self.name.upper()}"
        col = colors.HexColor(self.color)
        cx = self.aw / 2
        # framed panel
        inset = 26
        c.setStrokeColor(col)
        c.setLineWidth(1.1)
        c.roundRect(inset, inset, self.aw - 2 * inset, self.h - 2 * inset, 10,
                    stroke=1, fill=0)
        # corner diamonds
        for (x, y) in [(inset, inset), (self.aw - inset, inset),
                       (inset, self.h - inset), (self.aw - inset, self.h - inset)]:
            c.saveState(); c.translate(x, y); c.rotate(45)
            c.setFillColor(col); c.rect(-4, -4, 8, 8, stroke=0, fill=1)
            c.restoreState()
        # eyebrow
        c.setFont("Nunito-XB", 10)
        c.setFillColor(col)
        c.drawCentredString(cx, self.h - 150, f"P A R T   {self.pn}")
        # big number
        c.setFont("Fredoka-SB", 118)
        c.setFillColor(col)
        c.drawCentredString(cx, self.h - 268, str(self.pn))
        # english name
        c.setFillColor(NAVY)
        y = self.h - 330
        c.setFont("Fredoka-SB", 21)
        for ln in self._wrap_lines(self.name.upper(), "Fredoka-SB", 21, self.aw - 120):
            c.drawCentredString(cx, y, ln)
            y -= 27
        # urdu name (drawn manually, centered)
        ur_lines = ur_wrap(cat_ur(self.code), "Naskh", 15, self.aw - 160)
        c.setFont("Naskh", 15)
        c.setFillColor(darken(self.color, 0.2))
        yy = y - 34
        for ln in ur_lines:
            w = stringWidth(ln, "Naskh", 15)
            c.drawString(cx - w / 2, yy, ln)
            yy -= 30
        # ornament
        yr = yy - 16
        c.setStrokeColor(col)
        c.setLineWidth(1)
        c.line(cx - 90, yr, cx - 10, yr)
        c.line(cx + 10, yr, cx + 90, yr)
        c.saveState(); c.translate(cx, yr); c.rotate(45)
        c.setFillColor(col); c.rect(-4, -4, 8, 8, stroke=0, fill=1)
        c.restoreState()
        # story range
        c.setFont("Nunito-XB", 10)
        c.setFillColor(GRAY)
        c.drawCentredString(cx, yr - 30, f"S T O R I E S   {self.rng}")
        # poetic taglines
        y2 = yr - 78
        c.setFont("Nunito-I", 11.5)
        c.setFillColor(GRAY)
        for ln in self._wrap_lines(PART_TAG_EN[self.code], "Nunito-I", 11.5, self.aw - 200):
            c.drawCentredString(cx, y2, ln)
            y2 -= 17
        y2 -= 14
        c.setFont("Naskh", 12.5)
        c.setFillColor(darken(self.color, 0.1))
        for ln in ur_wrap(PART_TAG_UR[self.code], "Naskh", 12.5, self.aw - 200):
            w = stringWidth(ln, "Naskh", 12.5)
            c.drawString(cx - w / 2, y2, ln)
            y2 -= 26
        # decorative star dots bottom
        c.setFillColor(lighten(self.color, 0.55))
        yy2 = inset + 34
        step = 26
        n = int((self.aw - 160) // step)
        x0 = cx - (n - 1) * step / 2
        for i in range(n):
            r = 2.2 if i % 2 == 0 else 1.3
            c.circle(x0 + i * step, yy2, r, stroke=0, fill=1)


class StoryHeader(Flowable):
    keepWithNext = 1

    def __init__(self, story):
        super().__init__()
        self.s = story
        self.color = CAT_COLOR[story["category"]]

    def wrap(self, aw, ah):
        self.aw = aw
        s = self.s
        self.title_lines = []
        words = s["title_en"].upper().split()
        cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if stringWidth(t, "Fredoka-SB", 19) <= aw - 78 or not cur:
                cur = t
            else:
                self.title_lines.append(cur)
                cur = w
        if cur:
            self.title_lines.append(cur)
        self.ur_lines = ur_wrap(s["title_ur"], "Naskh", 14.5, aw)
        th = len(self.title_lines) * 24
        uh = len(self.ur_lines) * 28
        self.h = 14 + max(46, th) + uh + 16 + 12
        return (aw, self.h)

    def draw(self):
        c = self.canv
        s, col = self.s, colors.HexColor(self.color)
        # number badge
        c.setFillColor(col)
        c.roundRect(0, self.h - 52, 44, 44, 9, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Fredoka-SB", 19)
        c.drawCentredString(22, self.h - 38, str(s["number"]))
        # english title
        c.setFillColor(NAVY)
        y = self.h - 20
        c.setFont("Fredoka-SB", 19)
        for ln in self.title_lines:
            c.drawString(58, y, ln)
            y -= 24
        # urdu title
        c.setFillColor(darken(self.color, 0.25))
        c.setFont("Naskh", 14.5)
        yy = y - 18
        for ln in self.ur_lines:
            w = stringWidth(ln, "Naskh", 14.5)
            c.drawString(self.aw - w, yy, ln)
            yy -= 28
        # meta line
        meta = (f"LEVEL {s['level']}   ·   AGES {s['age']}   ·   "
                f"{s['category_name'].upper()}")
        c.setFillColor(GRAY)
        c.setFont("Nunito-XB", 8.3)
        c.drawString(58, yy - 6, meta)
        # rule
        c.setStrokeColor(col)
        c.setLineWidth(1.4)
        c.line(0, yy - 18, self.aw, yy - 18)
        c.setStrokeColor(lighten(self.color, 0.6))
        c.setLineWidth(0.8)
        c.line(0, yy - 22, self.aw, yy - 22)


class QBox(Flowable):
    """Bilingual (English + Urdu) questions / reflection / activity box."""
    PAD = 12
    EN_SIZE, EN_LEAD = 9.8, 14
    UR_SIZE, UR_LEAD = 10.5, 16.5
    UR_NUM = ["۱", "۲", "۳"]
    UR_LABELS = {
        "q": "آئیے بات کریں",
        "reflect": "گہرائی میں سوچیں",
        "activity": "خود آزمائیے",
    }

    def __init__(self, story):
        super().__init__()
        self.s = story
        self.color = CAT_COLOR[story["category"]]

    def _sections(self, inner):
        """-> [(label_en, label_ur, en_font, [(en_item, [ur_lines]), ...])]."""
        s = self.s
        def wrap_en(items, font, size):
            out = []
            for it in items:
                words, lines, cur = it.split(), [], ""
                for w in words:
                    t = (cur + " " + w).strip()
                    if stringWidth(t, font, size) <= inner or not cur:
                        cur = t
                    else:
                        lines.append(cur)
                        cur = w
                if cur:
                    lines.append(cur)
                out.append(lines)
            return out

        q_en = [f"{i+1}.  {q}" for i, q in enumerate(s["questions"])]
        q_ur = [f"{self.UR_NUM[i]}. {qu}" for i, qu in enumerate(s.get("questions_ur", []))]
        return [
            ("LET'S TALK ABOUT IT", self.UR_LABELS["q"], "Nunito",
             list(zip(wrap_en(q_en, "Nunito", self.EN_SIZE),
                      ur_wrap_pairs(q_ur, self.UR_SIZE, inner)))),
            ("THINK DEEPER", self.UR_LABELS["reflect"], "Nunito-I",
             list(zip(wrap_en([s["reflect"]], "Nunito-I", self.EN_SIZE),
                      ur_wrap_pairs([s.get("reflect_ur", "")], self.UR_SIZE, inner)))),
            ("TRY IT YOURSELF", self.UR_LABELS["activity"], "Nunito",
             list(zip(wrap_en([s["activity"]], "Nunito", self.EN_SIZE),
                      ur_wrap_pairs([s.get("activity_ur", "")], self.UR_SIZE, inner)))),
        ]

    def wrap(self, aw, ah):
        self.aw = aw
        inner = aw - 2 * self.PAD - 6
        self.inner = inner
        total = 2 * self.PAD
        self.sections = self._sections(inner)
        for _, _, _, items in self.sections:
            for en_lines, ur_lines in items:
                total += len(en_lines) * self.EN_LEAD
                total += len(ur_lines) * self.UR_LEAD
                total += 3
            total += 20 + 12
        self.h = total + 6
        return (aw, self.h)

    def draw(self):
        c = self.canv
        c.setFillColor(lighten(self.color, 0.9))
        c.setStrokeColor(lighten(self.color, 0.45))
        c.setLineWidth(0.9)
        c.roundRect(0, 0, self.aw, self.h, 8, stroke=1, fill=1)
        c.setFillColor(self.color)
        c.rect(0, 6, 3.5, self.h - 12, stroke=0, fill=1)
        x = self.PAD
        inner = self.inner
        y = self.h - self.PAD

        def heading(t, ur_t):
            nonlocal y
            c.setFillColor(darken(self.color, 0.3))
            c.setFont("Nunito-XB", 9)
            c.drawString(x, y - 9, t)
            if ur_t:
                ur = shape(ur_t)
                c.setFont("Naskh", 10)
                c.drawRightString(x + inner, y - 10, ur)
            c.setStrokeColor(lighten(self.color, 0.5))
            c.setLineWidth(0.6)
            c.line(x, y - 14, x + inner, y - 14)
            y -= 21

        def en_para(en_lines, font, color=INK):
            nonlocal y
            c.setFont(font, self.EN_SIZE)
            c.setFillColor(color)
            for ln in en_lines:
                c.drawString(x, y - self.EN_SIZE, ln)
                y -= self.EN_LEAD

        def ur_para(ur_lines, color=INK):
            nonlocal y
            c.setFont("Naskh", self.UR_SIZE)
            c.setFillColor(color)
            for ln in ur_lines:
                c.drawRightString(x + inner, y - self.UR_SIZE, ln)
                y -= self.UR_LEAD
            y -= 3

        for label_en, label_ur, en_font, items in self.sections:
            heading(label_en, label_ur)
            for en_lines, ur_lines in items:
                en_para(en_lines, en_font, GRAY if label_en == "THINK DEEPER" else INK)
                ur_para(ur_lines, GRAY if label_en == "THINK DEEPER" else INK)
            y -= 12


class TrackerGrid(Flowable):
    def __init__(self, count=100, cols=10):
        super().__init__()
        self.count, self.cols = count, cols
        self.cell_w = (FRAME_W - (cols - 1) * 6) / cols
        self.cell_h = 30
        self.rows = (count + cols - 1) // cols
        self.h = self.rows * (self.cell_h + 6) + 10

    def wrap(self, aw, ah):
        self.aw = aw
        return (aw, self.h)

    def draw(self):
        c = self.canv
        for n in range(1, self.count + 1):
            r, cl = divmod(n - 1, self.cols)
            x = cl * (self.cell_w + 6)
            y = self.h - (r + 1) * (self.cell_h + 6) + 6
            c.setStrokeColor(LGRAY)
            c.setLineWidth(0.7)
            c.setFillColor(colors.HexColor("#FBFCFE"))
            c.roundRect(x, y, self.cell_w, self.cell_h, 5, stroke=1, fill=1)
            c.setFillColor(NAVY)
            c.setFont("Fredoka-SB", 9)
            c.drawString(x + 7, y + self.cell_h - 14, f"{n:02d}")
            c.setStrokeColor(LGRAY)
            c.rect(x + self.cell_w - 16, y + 6, 9, 9, stroke=1, fill=0)


# ---------------- glossary data ----------------
GLOSSARY = [
    ("adventure", "a journey full of risk, surprise and discovery", "مہم جوئی"),
    ("astrolabe", "an old brass instrument that used the stars to find your way", "اسطرلاب"),
    ("banyan", "a huge fig tree that grows new trunks from its branches", "برگد"),
    ("barrier", "something that blocks a way or keeps things apart", "رکاوٹ"),
    ("camouflage", "colours or shapes that let an animal hide in plain sight", "چھپنے کی صلاحیت"),
    ("caravanserai", "a resting place for travellers and their camels on old trade roads", "کارواں سرائے"),
    ("chameleon", "a lizard famous for changing the colour of its skin", "گرگٹ"),
    ("compost", "decayed kitchen and garden waste that feeds the soil", "کھاد / کمپوسٹ"),
    ("constellation", "a pattern of stars that people imagine as a picture", "ستاروں کا جھرمٹ"),
    ("crane", "a tall, graceful bird that travels huge distances when it flies", "سارس"),
    ("crescent", "the curved shape of the moon when only a sliver is lit", "ہلال"),
    ("crutch", "a support that helps someone walk while a leg heals", "بیساکھی"),
    ("drought", "a long time with so little rain that land and wells dry up", "خشک سالی"),
    ("dyslexia", "a common learning difference that makes reading letters harder", "ڈسلیکسیا"),
    ("expedition", "a planned journey to explore somewhere difficult to reach", "کوئش / مہم"),
    ("flood", "an overflow of water that covers land that is usually dry", "سیلاب"),
    ("glacier", "a huge, slow-moving river of ice on high mountains", "برفانی دریا"),
    ("heritage", "the traditions, places and stories handed down to us", "ورثہ"),
    ("latitude", "how far north or south a place is, measured from the equator", "عرض بلد"),
    ("lighthouse", "a tower with a bright light that guides ships safely", "منارہ / لائٹ ہاؤس"),
    ("manuscript", "a handwritten book or document from before printing", "مسودہ"),
    ("migration", "the seasonal journey of birds or animals from place to place", "ہجرت"),
    ("monsoon", "the season of heavy rains, especially in South Asia", "موسلہ / مون سون"),
    ("nest", "a bird's home, built to keep eggs and chicks safe", "آشیانہ"),
    ("observatory", "a place built for watching and studying the sky", "رصدگاہ"),
    ("orbit", "the curved path of an object travelling around a planet or star", "مدار"),
    ("orchard", "a field of fruit trees grown for food", "باغ / بستان"),
    ("panchayat", "a village council that makes decisions together", "پنچایت"),
    ("pollution", "harmful dirt, smoke or waste that damages air, water or land", "آلودگی"),
    ("preservation", "keeping something safe from damage, decay or loss", "تحفظ"),
    ("reservoir", "a large man-made lake that stores water for later use", "پانی کا ذخیرہ"),
    ("satellite", "an object that circles a planet; also a machine we launch into orbit", "سیٹلائٹ"),
    ("scholar", "someone who studies deeply and learns a great deal", "عالم / محقق"),
    ("seedling", "a very young plant that has just grown from a seed", "پودا / ننھا بیج"),
    ("solar", "powered by energy from the sun", "شمسی"),
    ("telescope", "a tool that makes far-away things look closer", "دوربین"),
    ("tentacles", "long, flexible arms some sea creatures use to feel and grab", "متکلمے"),
    ("tradition", "a custom passed down through generations", "روایت"),
    ("trellis", "a frame that supports climbing plants", "جالی"),
    ("vulture", "a large bird that cleans nature by eating what is already dead", "گدھ"),
    ("water cycle", "the endless journey of water: sea, vapour, cloud, rain, river", "پانی کا چکر"),
    ("willow", "a tree with slender branches that grows near water", "بید"),
    ("witness", "someone who sees an event happen with their own eyes", "گواہ"),
    ("zigzag", "a line that turns sharply left and right, like a mountain path", "ٹیڑھا میڑھا"),
]


# ---------------- doc template ----------------
CURRENT_LABEL = ["BILINGUAL STORIES"]


class BookDoc(BaseDocTemplate):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._seen_keys = set()

    def beforeDocument(self):
        self._seen_keys = set()

    def afterFlowable(self, flowable):
        if isinstance(flowable, TOCAnchor):
            self.notify("TOCEntry", (flowable.level, flowable.text, self.page))
            if flowable.outline not in self._seen_keys:
                self._seen_keys.add(flowable.outline)
                try:
                    self.canv.bookmarkPage(flowable.outline)
                    self.canv.addOutlineEntry(flowable.outline, flowable.outline,
                                              level=flowable.level, closed=(flowable.level == 0))
                except Exception:
                    pass


def _footer(c, doc, show_number=True):
    c.saveState()
    c.setFont("Nunito", 8)
    c.setFillColor(LGRAY)
    y = 34
    c.drawString(M_L, y, "100 Little Adventures")
    c.drawRightString(PAGE_W - M_R, y, "DigiNest")
    if show_number:
        c.setFillColor(GRAY)
        c.setFont("Nunito-Bold", 8.5)
        c.drawCentredString(PAGE_W / 2, y, str(doc.page))
    c.restoreState()


def on_cover(c, doc):
    c.drawImage(str(ART / "front_embed.jpg"), 0, 0, PAGE_W, PAGE_H,
                preserveAspectRatio=False)


def on_front(c, doc):
    _footer(c, doc, show_number=True)


def on_divider(c, doc):
    c.saveState()
    c.setFont("Nunito-Bold", 8.5)
    c.setFillColor(GRAY)
    c.drawCentredString(PAGE_W / 2, 34, str(doc.page))
    c.restoreState()


def on_body(c, doc):
    c.saveState()
    # header
    c.setFont("Nunito", 7.8)
    c.setFillColor(LGRAY)
    c.drawString(M_L, PAGE_H - 40, "100 LITTLE ADVENTURES")
    c.drawRightString(PAGE_W - M_R, PAGE_H - 40, CURRENT_LABEL[0])
    c.setStrokeColor(colors.HexColor("#D9DDE3"))
    c.setLineWidth(0.6)
    c.line(M_L, PAGE_H - 46, PAGE_W - M_R, PAGE_H - 46)
    c.restoreState()
    _footer(c, doc, show_number=True)


def on_back(c, doc):
    c.drawImage(str(ART / "back_embed.jpg"), 0, 0, PAGE_W, PAGE_H,
                preserveAspectRatio=False)


def make_doc(path):
    doc = BookDoc(str(path), pagesize=A4, leftMargin=M_L, rightMargin=M_R,
                  topMargin=M_T, bottomMargin=M_B,
                  title="100 Little Adventures — Bilingual English–Urdu Storybook",
                  author="DigiNest",
                  subject="100 original bilingual stories for young readers")
    frame = Frame(M_L, M_B, FRAME_W, FRAME_H, id="main",
                  leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0)
    full = Frame(0, 0, PAGE_W, PAGE_H, id="full",
                 leftPadding=0, bottomPadding=0, rightPadding=0, topPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[full], onPage=on_cover),
        PageTemplate(id="Front", frames=[frame], onPage=on_front),
        PageTemplate(id="Divider", frames=[frame], onPage=on_divider),
        PageTemplate(id="Body", frames=[frame], onPage=on_body),
        PageTemplate(id="Back", frames=[full], onPage=on_back),
    ])
    return doc


STORIES = []


def cat_ur(code):
    ur_map = {s["category"]: s["category_ur"] for s in STORIES}
    return ur_map[code]


# ---------------- content builders ----------------
def front_matter(fl):
    # ---- title page ----
    fl.append(Spacer(1, 90))
    fl.append(Paragraph("D I G I N E S T", S["eyebrow"]))
    fl.append(DiamondRule(160, GOLD))
    fl.append(Spacer(1, 60))
    fl.append(Paragraph("100", ParagraphStyle("t1", fontName="Fredoka-SB", fontSize=110,
                                              leading=118, alignment=TA_CENTER,
                                              textColor=NAVY)))
    fl.append(Paragraph("LITTLE ADVENTURES",
                        ParagraphStyle("t2", fontName="Fredoka-SB", fontSize=38,
                                       leading=46, alignment=TA_CENTER, textColor=NAVY)))
    fl.append(Spacer(1, 16))
    fl.append(Paragraph("100 Original Stories of Adventure, Mystery, Imagination,<br/>"
                        "Courage &amp; Discovery", S["subtitle"]))
    fl.append(Spacer(1, 30))
    fl.append(ur_inline("سو چھوٹی مہم جوئیاں", size=22, color=darken("#D9A430", 0.15)))
    fl.append(ur_inline("ایک سو اصل کہانیاں — مہم جوئی، اسرار، تخیل، حوصلہ اور دریافت",
                        size=12.5, color=GRAY))
    fl.append(Spacer(1, 46))
    fl.append(DiamondRule(220, GOLD))
    fl.append(Spacer(1, 26))
    fl.append(Paragraph("English–Urdu Bilingual Edition  ·  Ages 6–16  ·  12 Themed Parts",
                        ParagraphStyle("te", fontName="Nunito-XB", fontSize=10,
                                       leading=14, alignment=TA_CENTER, textColor=GRAY)))
    fl.append(Spacer(1, 60))
    fl.append(Paragraph("DigiNest  ·  Digital Edition  ·  2026",
                        ParagraphStyle("tp", fontName="Nunito", fontSize=9,
                                       leading=13, alignment=TA_CENTER, textColor=LGRAY)))
    fl.append(NextPageTemplate("Front"))
    fl.append(PageBreak())

    # ---- copyright & disclaimer ----
    fl.append(Spacer(1, 60))
    fl.append(Paragraph("100 LITTLE ADVENTURES",
                        ParagraphStyle("c1", fontName="Fredoka-SB", fontSize=13,
                                       leading=18, textColor=NAVY)))
    fl.append(Paragraph("100 Original Stories of Adventure, Mystery, Imagination, Courage &amp; Discovery",
                        ParagraphStyle("c2", fontName="Nunito", fontSize=9,
                                       leading=13, textColor=GRAY)))
    fl.append(Spacer(1, 18))
    cp = [
        "Copyright © 2026 DigiNest. All rights reserved.",
        "This digital edition is intended for personal, family and classroom reading. No part of "
        "this publication — including the stories, translations, questions, activities, artwork and "
        "design — may be copied, resold or redistributed, in whole or in part, without the publisher's "
        "written permission, beyond the brief quotations allowed for reviews.",
        "First Digital Edition · December 2026 · Produced by the DigiNest Story Team.",
        "<b>Original work.</b> All one hundred stories, their Urdu translations, and all questions and "
        "activities were written originally for this collection. No story is copied from, adapted from, "
        "or based on any existing copyrighted book, film, game or character, and no real copyrighted "
        "figures appear anywhere in this book.",
        "<b>Fiction disclaimer.</b> All stories in this book are works of fiction. Names, characters, "
        "places and incidents are products of the imagination or are used fictitiously, and any "
        "resemblance to actual persons, living or dead, or actual events is unintended. Stories set in "
        "historical or real-world places are imaginative journeys inspired by general history and "
        "culture; they are not factual accounts or biographies.",
        "<b>Typefaces &amp; tools.</b> Set in Nunito™ and Fredoka™ (English) and Noto Naskh Arabic™ "
        "(Urdu), all under the SIL Open Font License 1.1, © their respective authors (Google LLC and "
        "others). Cover and interior artwork created originally for this edition.",
        "Please read the stories in whatever language your heart chooses first — the other one will "
        "be waiting for you.",
    ]
    for p in cp:
        fl.append(Paragraph(p, S["small_gray"]))
    fl.append(PageBreak())

    # ---- dedication ----
    fl.append(Spacer(1, 150))
    fl.append(DiamondRule(140, GOLD))
    fl.append(Spacer(1, 40))
    fl.append(Paragraph("For every young reader who looks at the night sky and asks,<br/>"
                        "<i>“What if?”</i><br/>—and for every parent and teacher who answers with a story.",
                        S["dedication"]))
    fl.append(Spacer(1, 40))
    fl.append(ur_inline("ہر اس ننھے قاری کے نام جو رات کے آسمان کو دیکھ کر پوچھتا ہے، «اگر…؟»", 12.5))
    fl.append(ur_inline("— اور ہر والدین اور استاد کے نام جو جواب میں ایک کہانی سنا دیتے ہیں۔", 12.5))
    fl.append(PageBreak())

    # ---- welcome ----
    fl.append(Spacer(1, 30))
    fl.append(Paragraph("Welcome, Dear Reader", S["h2"]))
    fl.append(DiamondRule(120, GOLD))
    fl.append(Spacer(1, 16))
    welcome_en = [
        "This book is a door. Actually, it is one hundred doors.",
        "Behind them you will find a thief who steals memories, a dragon who is afraid of fire, "
        "a robot learning to dream, a garden growing on the Moon, a boy who collects shadows, and "
        "children just like you solving mysteries, facing storms, planting forests and making "
        "difficult choices. Some stories will make you laugh. Some may make you hold your breath. "
        "One or two might make you wipe your eyes and pretend it was the wind.",
        "Every story in this book is told twice: first in English, then in Urdu. You can read the "
        "English first and then discover the Urdu, or the other way around, or both together, line by "
        "line. The two versions are full partners — neither is a summary of the other. Both tell the "
        "whole story.",
        "You do not have to read this book in order. Open any door. Follow any firefly. The questions "
        "after each story are not tests — they are invitations to think and talk. The activities are "
        "excuses to create something of your own. And the last page of this book is not an ending; it "
        "is a door left open, for the stories you will write yourself.",
        "Welcome to the hundred adventures. Your first one begins right after this page.",
    ]
    for p in welcome_en:
        fl.append(Paragraph(esc(p), S["front_body"]))
    fl.append(Spacer(1, 14))
    fl.append(Paragraph("خوش آمدید، پیارے قاری!", ParagraphStyle(
        "wur1", fontName="Naskh", fontSize=15, leading=26, alignment=TA_RIGHT,
        textColor=NAVY, spaceAfter=8)))
    welcome_ur = [
        "یہ کتاب ایک دروازہ ہے۔ دراصل یہ سو دروازے ہیں۔",
        "ان کے پیچھے تمہیں وہ چور ملے گا جو یادیں چراتا ہے، وہ ڈریگن جو آگ سے ڈرتا ہے، وہ روبوٹ جو خواب دیکھنا سیکھ رہا ہے، چاند پر اگایا گیا باغ، وہ لڑکا جو سائے جمع کرتا ہے، اور تمہاری طرح کے بچے جو اسرار حل کرتے ہیں، طوفانوں کا سامنا کرتے ہیں، جنگل لگاتے ہیں اور مشکل فیصلے کرتے ہیں۔ کچھ کہانیاں تمہیں ہنسائیں گی۔ کچھ میں تمہاری سانس رک جائے گی۔ ایک یا دو اتنی حسین ہوں گی کہ تم آنکھیں پونچھ کر کہو گے کہ شاید ہوا ہی تھی۔",
        "اس کتاب کی ہر کہانی دو بار سنانے جاتی ہے: پہلے انگریزی میں، پھر اردو میں۔ تم انگریزی پہلے پڑھ سکتے ہو اور پھر اردو دریافت کر سکتے ہو، یا اس کے برعکس، یا دونوں کو ساتھ ساتھ۔ دونوں نسخے مکمل ساتھی ہیں — کوئی ایک دوسرے کا خلاصہ نہیں ہے۔ دونوں پوری کہانی کہتے ہیں۔",
        "تمہیں اس کتاب کو ترتیب سے پڑھنے کی ضرورت نہیں۔ کوئی بھی دروازہ کھولو۔ کسی بھی جگنو کا پیچھا کرو۔ ہر کہانی کے بعد دیے گئے سوالات امتحان نہیں — وہ سوچنے اور بات کرنے کی دعوتیں ہیں۔ سرگرمیاں تمہاری اپنی کچھ بنانے کے بہانے ہیں۔ اور اس کتاب کا آخری صفحہ کوئی اختتام نہیں؛ وہ کھلا ہوا دروازہ ہے، ان کہانیوں کے لیے جو تم خود لکھو گے۔",
        "سو مہم جوئیوں میں خوش آمدید۔ تمہاری پہلی مہم اسی صفحے کے بعد شروع ہوتی ہے۔",
    ]
    for p in welcome_ur:
        fl.append(ur_para(p, size=12.5, leading=25, maxw=FRAME_W - 8))
    fl.append(PageBreak())

    # ---- how to use / parent guide ----
    fl.append(Spacer(1, 24))
    fl.append(Paragraph("How to Use This Book", S["h2"]))
    fl.append(DiamondRule(120, GOLD))
    fl.append(Spacer(1, 14))
    steps = [
        ("1. Choose a story — any story.", "The twelve parts are themed, but every story stands on its "
         "own. Follow your mood: mystery tonight, humour tomorrow."),
        ("2. Read it in the language you dream in.", "Then read the other version. You will notice "
         "interesting differences — some jokes wear different clothes in a new language."),
        ("3. Talk about the three questions.", "They check real understanding, not memory of sentences. "
         "There are no wrong conversations."),
        ("4. Answer the reflection question honestly.", "It is a small mirror. You can think it, say it, "
         "or write it in a notebook — no one is grading you."),
        ("5. Try the activity.", "Every activity is small and playful. Most need only paper, a pencil "
         "and a little courage."),
        ("6. Colour your tracker.", "One hundred squares are waiting. Fill them slowly and proudly."),
    ]
    for t, d in steps:
        fl.append(Paragraph(f"<b>{t}</b> {esc(d)}", S["front_body"]))
    fl.append(Spacer(1, 10))
    fl.append(ur_para("اس کتاب کو استعمال کرنے کا آسان طریقہ: کوئی بھی کہانی چنیں، اپنی زبان میں پڑھیں، "
                      "پھر دوسری زبان میں۔ تین سوالات پر گھر یا کلاس میں بات کریں، سوچنے والے سوال کا "
                      "ایمانداری سے جواب دیں، سرگرمی ضرور آزمائیں، اور ٹریکر میں اپنا مربع رنگیں۔ اسی طرح "
                      "ایک ایک کہانی کرتے ہوئے تم سو دروازے کھول لو گے۔", size=12, leading=24))
    fl.append(PageBreak())

    fl.append(Paragraph("A Guide for Parents &amp; Educators", S["h2"]))
    fl.append(DiamondRule(120, GOLD))
    fl.append(Spacer(1, 14))
    guide = [
        "<b>The bilingual design.</b> Each story appears first in English, then in complete Urdu — not a "
        "summary. Research on bilingual reading suggests that parallel full texts build vocabulary and "
        "confidence in both languages. Younger readers may prefer one language per sitting; stronger "
        "readers can compare passages, hunt for how dialogue changes, or retell one version from the other.",
        "<b>Reading levels.</b> Every story carries a level badge. Levels are guides, not gates — a "
        "seven-year-old may love a Level 3 mystery read aloud, and a twelve-year-old may happily revisit "
        "a Level 2 favourite.",
        "<b>The questions.</b> The three comprehension questions test real understanding of plot, "
        "character and cause. The reflection question is open and personal — best discussed, not "
        "marked. The creative activity is designed to be done with paper, pencil and household "
        "materials.",
        "<b>In the classroom.</b> These stories work well for reader's theatre (dialogue-heavy ones), "
        "vocabulary harvests (pick five new words per story), translation comparison (older students), "
        "and story mapping (setting, problem, turning point, resolution). The twelve parts make natural "
        "monthly themes.",
        "<b>Content notes.</b> Stories are family-friendly. Suspense stays gentle; there is no graphic "
        "violence, romance or horror. Older-level stories explore real emotions — grief, illness, "
        "loneliness, disability — with care and hope.",
    ]
    for p in guide:
        fl.append(Paragraph(p, S["front_body"]))
    fl.append(Spacer(1, 8))
    # levels table (only levels actually used in this edition)
    lvl_rows = [
        ["Level", "Ages", "What it feels like", "Try starting with"],
        ["Level 2", "8–10", "Full plots, growing vocabulary, gentle twists", "Story 1 · Story 30"],
        ["Level 3", "10–12", "Layered mysteries, deeper feelings, longer arcs", "Story 35 · Story 88"],
        ["Level 4", "12–14", "Complex choices, reflective themes, richer prose", "Story 24 · Story 98"],
    ]
    tbl = Table(lvl_rows, colWidths=[FRAME_W * 0.11, FRAME_W * 0.10, FRAME_W * 0.51, FRAME_W * 0.28])
    tbl.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Nunito-XB"),
        ("FONTNAME", (0, 1), (0, -1), "Nunito-XB"),
        ("FONTNAME", (1, 1), (-1, -1), "Nunito"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.8),
        ("LEADING", (0, 0), (-1, -1), 12.5),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F3F6FA")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#C9CFD8")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
    ]))
    fl.append(tbl)
    fl.append(Spacer(1, 12))
    fl.append(ur_para("بچوں کے لیے تجویز: پڑھنے سے پہلے کہانی کا عنوان اور سرخی دیکھیں، اندازہ لگائیں کہ "
                      "کہانی کس بارے کی ہوگی، پھر پڑھیں۔ پڑھنے کے بعد تین سوالات پر پورے خاندان کے ساتھ "
                      "بات کریں۔ ہفتے میں کم از کم تین کہانیاں مقرر کریں اور ٹریکر رنگتے جائیں۔",
                      size=12, leading=24))
    fl.append(PageBreak())

    # ---- TOC ----
    fl.append(Paragraph("Table of Contents", S["toc_h"]))
    fl.append(DiamondRule(140, GOLD))
    fl.append(Spacer(1, 10))
    toc = TableOfContents()
    toc.dotsMinLevel = 1
    toc.levelStyles = [
        ParagraphStyle("toc0", fontName="Fredoka-SB", fontSize=11, leading=15,
                       textColor=NAVY, spaceBefore=10),
        ParagraphStyle("toc1", fontName="Nunito", fontSize=9.3, leading=13.6,
                       textColor=INK, leftIndent=24),
    ]
    fl.append(toc)
    fl.append(NextPageTemplate("Front"))
    fl.append(PageBreak())

    # ---- reading tracker ----
    fl.append(Paragraph("My Reading Adventure Tracker", S["tracker_h"]))
    fl.append(DiamondRule(140, GOLD))
    fl.append(Spacer(1, 6))
    fl.append(Paragraph("One square for every story you finish. Colour it, date it, and watch your "
                        "hundred doors open one by one. Ten squares make a constellation; a hundred "
                        "make a galaxy.",
                        ParagraphStyle("trk", fontName="Nunito-I", fontSize=10, leading=15,
                                       alignment=TA_CENTER, textColor=GRAY, spaceAfter=10)))
    fl.append(TrackerGrid(100, 10))
    fl.append(Spacer(1, 14))
    fl.append(Paragraph("My reading promise: I will read <b>____</b> stories a week. The first story I "
                        "will tell a friend about is story number <b>____</b>.",
                        ParagraphStyle("trk2", fontName="Nunito", fontSize=10.5, leading=16,
                                       alignment=TA_CENTER, textColor=INK)))
    fl.append(ur_para("میرا وعدہ: میں ہفتے میں ______ کہانیاں پڑھوں گا اور ہر کہانی کے بعد اپنا مربع رنگوں گا۔",
                      size=12, leading=24, align=TA_CENTER, maxw=FRAME_W - 8))
    fl.append(Spacer(1, 10))
    fl.append(Paragraph("Twelve badges to earn — one for every part of the book:",
                        ParagraphStyle("trk3", fontName="Nunito", fontSize=9.5, leading=14,
                                       alignment=TA_CENTER, textColor=GRAY)))
    badge_names = ["Pathfinder", "Detective", "Inventor", "Dreamer", "Friend", "Braveheart",
                   "Naturalist", "Historian", "Green Hero", "Captain", "Comedian", "Compass"]
    bw = (FRAME_W - 11 * 8) / 12
    bstyle = ParagraphStyle("badge", fontName="Nunito", fontSize=6.6, leading=9,
                            alignment=TA_CENTER)
    cells = []
    for i, b in enumerate(badge_names):
        col = CAT_COLOR[PART_INFO[i][0]]
        cells.append(Paragraph(f'<font color="{col}"><b>{i+1}</b></font><br/>{b}', bstyle))
    bt = Table([[c for c in cells]], colWidths=[bw] * 12)
    bt.setStyle(TableStyle([
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#C9CFD8")),
        ("INNERGRID", (0, 0), (-1, -1), 0.7, colors.HexColor("#C9CFD8")),
    ]))
    fl.append(bt)
    fl.append(NextPageTemplate("Divider"))
    fl.append(PageBreak())


def sections(fl):
    for pi, (code, name, rng) in enumerate(PART_INFO, start=1):
        fl.append(TOCAnchor(0, f"PART {pi} — {name}  (Stories {rng})",
                            outline=f"Part {pi}: {name}"))
        fl.append(SectionDivider(pi, code, name, rng, FRAME_H))
        fl.append(NextPageTemplate("Body"))
        fl.append(PageBreak())
        first, last = rng.split("–")
        for s in STORIES:
            if int(first) <= s["number"] <= int(last):
                story_block(fl, s)
    # reset template for end matter
    fl.append(NextPageTemplate("Front"))


def story_block(fl, s):
    col = CAT_COLOR[s["category"]]
    fl.append(CondPageBreak(320))
    fl.append(TOCAnchor(1, f"{s['number']}.  {s['title_en']}   (Level {s['level']})",
                        outline=f"Story {s['number']}: {s['title_en']}"))
    fl.append(StoryHeader(s))
    for para in s["body_en"].split("\n\n"):
        para = para.strip()
        if para:
            fl.append(Paragraph(esc(para).replace("\n", "<br/>"),
                                ParagraphStyle("b", fontName="Nunito", fontSize=10.8,
                                               leading=16.6, alignment=TA_JUSTIFY,
                                               textColor=INK, spaceAfter=7)))
    fl.append(Spacer(1, 8))
    for para in s["body_ur"].split("\n\n"):
        para = para.strip()
        if para:
            fl.append(ur_para(para, size=12.5, leading=25, maxw=FRAME_W - 6,
                              space_after=9))
    fl.append(Spacer(1, 4))
    fl.append(KeepTogether(QBox(s)))
    fl.append(Spacer(1, 14))


def end_matter(fl):
    fl.append(PageBreak())
    # ---- glossary ----
    fl.append(Paragraph("Little Glossary of Big Words", S["toc_h"]))
    fl.append(DiamondRule(140, GOLD))
    fl.append(Spacer(1, 8))
    fl.append(Paragraph("Words you will meet on your hundred adventures, in both languages.",
                        ParagraphStyle("g0", fontName="Nunito-I", fontSize=10, leading=15,
                                       alignment=TA_CENTER, textColor=GRAY, spaceAfter=12)))
    head = [Paragraph("WORD", S["gloss_head"]), Paragraph("WHAT IT MEANS", S["gloss_head"]),
            Paragraph(escape(shape("اردو")), ParagraphStyle("ghu", fontName="Naskh",
                      fontSize=10, leading=15, alignment=TA_CENTER, textColor=colors.white))]
    rows = [head]
    for w, d, u in GLOSSARY:
        rows.append([Paragraph(esc(w), S["gloss_word"]), Paragraph(esc(d), S["gloss_def"]),
                     Paragraph(escape(shape(u)), ParagraphStyle("gu", fontName="Naskh",
                               fontSize=10.5, leading=16, alignment=TA_CENTER, textColor=INK))])
    half = (len(rows) - 1 + 1) // 2
    col_w = [FRAME_W * 0.17, FRAME_W * 0.55, FRAME_W * 0.28]
    t1 = Table(rows[:1 + half], colWidths=col_w, repeatRows=1)
    t2 = Table([rows[0]] + rows[1 + half:], colWidths=col_w, repeatRows=1)
    base_style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("FONTNAME", (0, 0), (-1, -1), "Nunito"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#C9CFD8")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F3F6FA")]),
    ]
    t1.setStyle(TableStyle(base_style))
    t2.setStyle(TableStyle(base_style))
    fl.append(t1)
    fl.append(Spacer(1, 14))
    fl.append(t2)
    fl.append(PageBreak())

    # ---- closing message ----
    fl.append(Spacer(1, 70))
    fl.append(Paragraph("The Last Page Is a Door Left Open", S["h2"]))
    fl.append(DiamondRule(130, GOLD))
    fl.append(Spacer(1, 16))
    closing_en = [
        "You have reached the hundredth door, and if you have been colouring your tracker, you know "
        "exactly what that feels like. But here is a secret: this book was never really about the "
        "hundred stories inside it. It was about the thousand stories you will carry out of it.",
        "You now know that mysteries reward the patient, that courage and fear can share the same "
        "heartbeat, that a garden can grow on the Moon and a friendship can survive three silent "
        "years. You know that cleverness is kinder than force, that listening is a kind of "
        "leadership, and that the letters moving on a page are not moving away from you — they are "
        "waiting for you to catch up.",
        "So keep going. Write the story that ends the unfinished book. Plant the tree you will never "
        "sit under. Say the apology you have been carrying. Learn the words in both your languages "
        "and use them gently.",
        "And when someone asks you what is behind the hundredth door, smile and tell them the truth: "
        "the reader.",
    ]
    for p in closing_en:
        fl.append(Paragraph(esc(p), S["end_body"]))
    fl.append(Spacer(1, 16))
    closing_ur = [
        "تم سو واں دروازے تک پہنچ گئے ہو، اور اگر تم نے اپنا ٹریکر رنگا ہے تو تمہیں معلوم ہے کہ اس کا احساس کیسا ہوتا ہے۔ لیکن ایک راز سنیں: یہ کتاب کبھی اپنے اندر کی سو کہانیوں کے بارے میں نہیں تھی۔ یہ ہزار کہانیوں کے بارے میں تھی جو تم اس سے باہر لے جاؤ گے۔",
        "اب تم جانتے ہو کہ اسرار صابر لوگوں کے ساتھ رہتے ہیں، کہ حوصلہ اور خوف ایک ہی دھڑکن میں رہ سکتے ہیں، کہ چاند پر باغ اگ سکتا ہے اور دوستی تین خاموش سالوں سے زندہ رہ سکتی ہے۔ تم جانتے ہو کہ ذہانت طاقت سے زیادہ مہربان ہوتی ہے، کہ سننا بھی ایک قیادت ہے، اور کہ صفحے پر چلتے ہوئے حروف تم سے دور نہیں جا رہے — وہ تمہارا انتظار کر رہے ہیں کہ تم پہنچ جاؤ۔",
        "تو جاری رکھو۔ ادھوری کتاب کا اختتام لکھو۔ وہ درخت لگاؤ جس کے نیچے تم کبھی نہیں بیٹھو گے۔ وہ معافی کہو جو تم سالوں سے اپنے ساتھ لے کر گھوم رہے ہو۔ اپنی دونوں زبانوں کے الفاظ سیکھو اور انہیں نرمی سے استعمال کرو۔",
        "اور جب کوئی پوچھے کہ سو واں دروازے کے پیچھے کیا ہے، تو مسکرا کر سچ بتاؤ: قاری۔",
    ]
    for p in closing_ur:
        fl.append(ur_para(p, size=12.5, leading=25, maxw=FRAME_W - 8))
    fl.append(Spacer(1, 24))
    fl.append(DiamondRule(150, GOLD))
    fl.append(ur_inline("خوش رہو، پڑھتے رہو، اور ہر دروازہ کھولتے رہو۔", 13))
    fl.append(PageBreak())

    # ---- acknowledgments ----
    fl.append(Spacer(1, 40))
    fl.append(Paragraph("Acknowledgments", S["h2"]))
    fl.append(DiamondRule(120, GOLD))
    fl.append(Spacer(1, 16))
    ack = [
        "Every book is a team sport, even one written in a quiet room.",
        "Thank you to the open-source community whose generous tools made this edition possible: the "
        "ReportLab, python-docx, Pillow, arabic-reshaper and python-bidi projects, and the Python "
        "language itself. Thank you to the type designers and the Google Fonts library for Nunito, "
        "Fredoka and Noto Naskh Arabic, released under the SIL Open Font License so that every "
        "child's book can be beautiful.",
        "Thank you to the unnamed teachers who read drafts aloud to their classrooms, to the families "
        "who test-read bedtime batches, and to every young reader who asked for “one more story” — "
        "this book is an answer to that request, one hundred times over.",
        "And thank you — reader — for opening the doors.",
    ]
    for p in ack:
        fl.append(Paragraph(esc(p), S["end_body"]))
    fl.append(PageBreak())

    # ---- about diginest ----
    fl.append(Spacer(1, 60))
    fl.append(Paragraph("About DigiNest", S["h2"]))
    fl.append(DiamondRule(120, GOLD))
    fl.append(Spacer(1, 20))
    fl.append(ur_inline("ڈیجی نیسٹ — کہانیوں کا گھر", 16))
    fl.append(Spacer(1, 14))
    about = [
        "DigiNest is a home for stories — a small digital nest where original children's books are "
        "hatched with care. We believe young readers deserve both wings: the wing of their own "
        "language and the wing of a second one, and that a good story can carry a child between two "
        "worlds without either one feeling foreign.",
        "Our books are written originally, edited carefully, and designed to be read on any screen or "
        "printed for any shelf. Every title is bilingual, every story complete, and every edition "
        "built with the hope that one line — somewhere in one hundred pages — will make a young "
        "reader look up and say, <i>“What if?”</i>",
        "100 Little Adventures is our flagship collection: one hundred doors, twelve rooms, two "
        "languages, and one hundred thousand ways to begin again.",
        "Stories that open young minds — that is the whole nest, built one book at a time.",
    ]
    for p in about:
        fl.append(Paragraph(p, S["end_body"]))
    fl.append(Spacer(1, 30))
    fl.append(Paragraph("D I G I N E S T", ParagraphStyle("ab", fontName="Nunito-XB",
                                                          fontSize=14, leading=18,
                                                          alignment=TA_CENTER, textColor=GOLD)))


def main():
    global STORIES
    register_fonts()
    build_styles()
    STORIES = json.loads(DATA.read_text(encoding="utf-8"))
    STORIES.sort(key=lambda s: s["number"])
    assert len(STORIES) == 100, len(STORIES)

    OUT.mkdir(exist_ok=True)
    pdf_path = OUT / "100_Little_Adventures_Bilingual.pdf"

    doc = make_doc(pdf_path)
    fl = []
    # cover page (first template is "Cover")
    fl.append(Spacer(1, 1))
    fl.append(NextPageTemplate("Front"))
    fl.append(PageBreak())
    front_matter(fl)
    fl.append(NextPageTemplate("Body"))
    sections(fl)
    end_matter(fl)
    # back cover
    fl.append(NextPageTemplate("Back"))
    fl.append(PageBreak())
    fl.append(Spacer(1, 1))

    passes = doc.multiBuild(fl)
    size = pdf_path.stat().st_size / 1e6
    print(f"PDF built in {passes} passes -> {pdf_path} ({size:.1f} MB, {doc.page} pages)")


if __name__ == "__main__":
    main()
