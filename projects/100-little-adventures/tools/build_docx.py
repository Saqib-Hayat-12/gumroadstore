#!/usr/bin/env python3
"""Build 100_Little_Adventures_Editable.docx (python-docx).

A complete, properly structured editable manuscript: styled headings, bilingual
TOC (field-based, refreshes in Word), themed sections, 100 bilingual stories,
questions, glossary, tracker and back matter. Urdu runs use RTL with complex-
script font sizing so Word renders correct right-to-left Naskh text.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, RGBColor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
DATA = ROOT / "content" / "stories.json"

NAVY = RGBColor(0x16, 0x23, 0x3B)
GRAY = RGBColor(0x6C, 0x74, 0x80)
INK = RGBColor(0x25, 0x30, 0x44)
GOLDC = RGBColor(0xD9, 0xA4, 0x30)

CAT_HEX = {
    "ADV": "E8792E", "MYS": "6B5CA5", "SCI": "2F8FAE", "FAN": "9B5DBB",
    "FRI": "3FA66F", "COU": "D14B4B", "NAT": "6FA34B", "HIS": "B08034",
    "ENV": "359E8F", "LEA": "4A6FB5", "HUM": "E36B8E", "INS": "D9A430",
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

def shape(t):
    """DOCX stores LOGICAL-order Urdu.

    Word (and LibreOffice / Google Docs) apply the Unicode Bidi Algorithm and
    do their own Arabic shaping at render time. Pre-shaping/pre-reordering
    here (arabic_reshaper + get_display, as the PDF pipeline needs) would be
    reversed a second time by Word, producing letter-reversed text.
    """
    return t


def set_ur(par, size=None, bold=False, color=None):
    """Mark a paragraph's runs as complex-script (RTL) Urdu."""
    pPr = par._p.get_or_add_pPr()
    bidi = OxmlElement("w:bidi")
    pPr.append(bidi)
    for r in par.runs:
        rPr = r._r.get_or_add_rPr()
        rtl = OxmlElement("w:rtl")
        rPr.append(rtl)
        pt = size
        if pt is None:
            sz = rPr.find(qn("w:sz"))
            pt = (int(sz.get(qn("w:val"))) / 2) if sz is not None else 11
        cs = OxmlElement("w:szCs")
        cs.set(qn("w:val"), str(int(pt * 2)))
        rPr.append(cs)
        if bold:
            bcs = OxmlElement("w:bCs")
            rPr.append(bcs)
        if color is not None:
            r.font.color.rgb = color


def shade(cell, hexstr):
    el = OxmlElement("w:shd")
    el.set(qn("w:val"), "clear")
    el.set(qn("w:fill"), hexstr)
    cell._tc.get_or_add_tcPr().append(el)


def par_border(par, color="D9A430", size=6, sides=("bottom",)):
    pPr = par._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    for s in sides:
        el = OxmlElement(f"w:{s}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:color"), color)
        pbdr.append(el)
    pPr.append(pbdr)


def field(par, code):
    r1 = par.add_run()
    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "begin")
    r1._r.append(fc)
    r2 = par.add_run()
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = code
    r2._r.append(it)
    r3 = par.add_run()
    fc2 = OxmlElement("w:fldChar"); fc2.set(qn("w:fldCharType"), "end")
    r3._r.append(fc2)


def centered(par):
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER


def main():
    stories = json.loads(DATA.read_text(encoding="utf-8"))
    stories.sort(key=lambda s: s["number"])
    assert len(stories) == 100

    doc = Document()

    # ---- base styles ----
    st = doc.styles["Normal"]
    st.font.name = "Nunito"
    st.font.size = Pt(10.5)
    st.font.color.rgb = INK
    rPr = st.element.get_or_add_rPr()
    rF = rPr.get_or_add_rFonts()
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rF.set(qn(attr), "Nunito")
    st.paragraph_format.space_after = Pt(7)
    st.paragraph_format.line_spacing = 1.25

    for name, size, color, before in [
        ("Heading 1", 22, NAVY, 16), ("Heading 2", 15, NAVY, 14),
        ("Heading 3", 12, RGBColor(0x25, 0x30, 0x44), 10),
    ]:
        s = doc.styles[name]
        s.font.name = "Nunito"
        s.font.size = Pt(size)
        s.font.color.rgb = color
        s.font.bold = True
        s.paragraph_format.space_before = Pt(before)
        s.paragraph_format.space_after = Pt(6)
        rf = s.element.get_or_add_rPr().get_or_add_rFonts()
        rf.set(qn("w:ascii"), "Nunito"); rf.set(qn("w:hAnsi"), "Nunito")

    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)  # A4
    sec.left_margin = sec.right_margin = Inches(0.9)
    sec.top_margin, sec.bottom_margin = Inches(0.85), Inches(0.8)

    # footer with page numbers
    fp = sec.footer.paragraphs[0]
    centered(fp)
    fp.add_run("100 Little Adventures  ·  DigiNest  ·  Page ")
    field(fp, "PAGE")

    # ---- title page ----
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("D I G I N E S T"); r.font.size = Pt(12); r.font.bold = True
    r.font.color.rgb = GOLDC
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("100"); r.font.size = Pt(72); r.font.bold = True; r.font.color.rgb = NAVY
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("LITTLE ADVENTURES"); r.font.size = Pt(30); r.font.bold = True
    r.font.color.rgb = NAVY
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("100 Original Stories of Adventure, Mystery, Imagination,\nCourage & Discovery")
    r.font.size = Pt(13); r.font.color.rgb = GRAY; r.font.italic = True
    p = doc.add_paragraph(); centered(p)
    r = p.add_run(shape("سو چھوٹی مہم جوئیاں")); r.font.size = Pt(20)
    r.font.color.rgb = GOLDC; set_ur(p, size=20)
    p = doc.add_paragraph(); centered(p)
    r = p.add_run(shape("انگریزی اور اردو زبان میں مکمل کہانیاں — بچوں اور نوجوان قاریوں کے لیے"))
    r.font.size = Pt(11); r.font.color.rgb = GRAY; set_ur(p, size=11)
    for _ in range(3):
        doc.add_paragraph()
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("English–Urdu Bilingual Edition  ·  Ages 6–16  ·  12 Themed Parts  ·  100 Stories")
    r.font.size = Pt(10); r.font.bold = True; r.font.color.rgb = GRAY
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("DigiNest  ·  Digital Edition  ·  2026"); r.font.size = Pt(9)
    r.font.color.rgb = GRAY
    doc.add_page_break()

    # ---- copyright ----
    doc.add_heading("Copyright & Publication Notes", level=1)
    cp = [
        "Copyright © 2026 DigiNest. All rights reserved.",
        "This digital edition is intended for personal, family and classroom reading. No part of this "
        "publication — including the stories, translations, questions, activities, artwork and design — "
        "may be copied, resold or redistributed, in whole or in part, without the publisher's written "
        "permission, beyond the brief quotations allowed for reviews. First Digital Edition, December 2026.",
        "Original work. All one hundred stories, their Urdu translations, and all questions and activities "
        "were written originally for this collection. No story is copied from, adapted from, or based on "
        "any existing copyrighted book, film, game or character, and no real copyrighted figures appear "
        "anywhere in this book.",
        "Fiction disclaimer. All stories in this book are works of fiction. Names, characters, places and "
        "incidents are products of the imagination or are used fictitiously, and any resemblance to actual "
        "persons, living or dead, or actual events is unintended. Stories set in historical or real-world "
        "places are imaginative journeys inspired by general history and culture; they are not factual "
        "accounts or biographies.",
        "Typefaces. This manuscript is designed for Nunito™ and Fredoka™ (English) and Noto Naskh Arabic™ "
        "(Urdu), all under the SIL Open Font License 1.1. If these fonts are not installed on your "
        "computer, Word will substitute others; the text itself is unaffected.",
        "Please read the stories in whatever language your heart chooses first — the other one will be "
        "waiting for you.",
    ]
    for c in cp:
        p = doc.add_paragraph(c)
        p.runs[0].font.size = Pt(9)
    doc.add_page_break()

    # ---- dedication ----
    for _ in range(6):
        doc.add_paragraph()
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("For every young reader who looks at the night sky and asks,\n“What if?”\n"
                  "— and for every parent and teacher who answers with a story.")
    r.font.size = Pt(13); r.font.italic = True
    p = doc.add_paragraph(); centered(p)
    r = p.add_run(shape("ہر اس ننھے قاری کے نام جو رات کے آسمان کو دیکھ کر پوچھتا ہے، «اگر…؟» — "
                        "اور ہر والدین اور استاد کے نام جو جواب میں ایک کہانی سنا دیتے ہیں۔"))
    r.font.size = Pt(12); set_ur(p, size=12)
    doc.add_page_break()

    # ---- welcome ----
    doc.add_heading("Welcome, Dear Reader", level=1)
    welcome = [
        "This book is a door. Actually, it is one hundred doors.",
        "Behind them you will find a thief who steals memories, a dragon who is afraid of fire, a robot "
        "learning to dream, a garden growing on the Moon, a boy who collects shadows, and children just "
        "like you solving mysteries, facing storms, planting forests and making difficult choices. Some "
        "stories will make you laugh. Some may make you hold your breath. One or two might make you wipe "
        "your eyes and pretend it was the wind.",
        "Every story in this book is told twice: first in English, then in Urdu. You can read the English "
        "first and then discover the Urdu, or the other way around, or both together, line by line. The "
        "two versions are full partners — neither is a summary of the other. Both tell the whole story.",
        "You do not have to read this book in order. Open any door. Follow any firefly. The questions "
        "after each story are not tests — they are invitations to think and talk. The activities are "
        "excuses to create something of your own. And the last page of this book is not an ending; it is "
        "a door left open, for the stories you will write yourself.",
        "Welcome to the hundred adventures. Your first one begins right after this page.",
    ]
    for wtxt in welcome:
        doc.add_paragraph(wtxt)
    p = doc.add_paragraph()
    r = p.add_run(shape("خوش آمدید، پیارے قاری!")); r.font.bold = True; r.font.size = Pt(13); set_ur(p, size=13)
    for wtxt in [
        "یہ کتاب ایک دروازہ ہے۔ دراصل یہ سو دروازے ہیں۔",
        "ان کے پیچھے تمہیں وہ چور ملے گا جو یادیں چراتا ہے، وہ ڈریگن جو آگ سے ڈرتا ہے، وہ روبوٹ جو خواب دیکھنا سیکھ رہا ہے، چاند پر اگایا گیا باغ، وہ لڑکا جو سائے جمع کرتا ہے، اور تمہاری طرح کے بچے جو اسرار حل کرتے ہیں، طوفانوں کا سامنا کرتے ہیں، جنگل لگاتے ہیں اور مشکل فیصلے کرتے ہیں۔ کچھ کہانیاں تمہیں ہنسائیں گی۔ کچھ میں تمہاری سانس رک جائے گی۔ ایک یا دو اتنی حسین ہوں گی کہ تم آنکھیں پونچھ کر کہو گے کہ شاید ہوا ہی تھی۔",
        "اس کتاب کی ہر کہانی دو بار سنانے جاتی ہے: پہلے انگریزی میں، پھر اردو میں۔ تم انگریزی پہلے پڑھ سکتے ہو اور پھر اردو دریافت کر سکتے ہو، یا اس کے برعکس، یا دونوں کو ساتھ ساتھ۔ دونوں نسخے مکمل ساتھی ہیں — کوئی ایک دوسرے کا خلاصہ نہیں ہے۔ دونوں پوری کہانی کہتے ہیں۔",
        "تمہیں اس کتاب کو ترتیب سے پڑھنے کی ضرورت نہیں۔ کوئی بھی دروازہ کھولو۔ کسی بھی جگنو کا پیچھا کرو۔ ہر کہانی کے بعد دیے گئے سوالات امتحان نہیں — وہ سوچنے اور بات کرنے کی دعوتیں ہیں۔ سرگرمیاں تمہاری اپنی کچھ بنانے کے بہانے ہیں۔ اور اس کتاب کا آخری صفحہ کوئی اختتام نہیں؛ وہ کھلا ہوا دروازہ ہے، ان کہانیوں کے لیے جو تم خود لکھو گے۔",
        "سو مہم جوئیوں میں خوش آمدید۔ تمہاری پہلی مہم اسی صفحے کے بعد شروع ہوتی ہے۔",
    ]:
        p = doc.add_paragraph(shape(wtxt))
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        set_ur(p, size=11.5)
    doc.add_page_break()

    # ---- how to use ----
    doc.add_heading("How to Use This Book", level=1)
    steps = [
        ("1. Choose a story — any story.", "The twelve parts are themed, but every story stands on its own. Follow your mood: mystery tonight, humour tomorrow."),
        ("2. Read it in the language you dream in.", "Then read the other version. You will notice interesting differences — some jokes wear different clothes in a new language."),
        ("3. Talk about the three questions.", "They check real understanding, not memory of sentences. There are no wrong conversations."),
        ("4. Answer the reflection question honestly.", "It is a small mirror. You can think it, say it, or write it in a notebook — no one is grading you."),
        ("5. Try the activity.", "Every activity is small and playful. Most need only paper, a pencil and a little courage."),
        ("6. Colour your tracker.", "One hundred squares are waiting (see the tracker table below). Fill them slowly and proudly."),
    ]
    for a, b in steps:
        p = doc.add_paragraph()
        r = p.add_run(a + " "); r.bold = True
        p.add_run(b)
    p = doc.add_paragraph(shape("اس کتاب کو استعمال کرنے کا آسان طریقہ: کوئی بھی کہانی چنیں، اپنی زبان میں پڑھیں، پھر دوسری زبان میں۔ "
                                "تین سوالات پر گھر یا کلاس میں بات کریں، سوچنے والے سوال کا ایمانداری سے جواب دیں، سرگرمی ضرور آزمائیں، "
                                "اور ٹریکر میں اپنا مربع رنگیں۔ اسی طرح ایک ایک کہانی کرتے ہوئے تم سو دروازے کھول لو گے۔"))
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_ur(p, size=11.5)

    doc.add_heading("A Guide for Parents & Educators", level=1)
    guide = [
        ("The bilingual design.", "Each story appears first in English, then in complete Urdu — not a summary. Parallel full texts "
         "build vocabulary and confidence in both languages. Younger readers may prefer one language per sitting; stronger readers "
         "can compare passages, hunt for how dialogue changes, or retell one version from the other."),
        ("Reading levels.", "Every story carries a level badge (Levels 2–4, ages 8–14). Levels are guides, not gates — a "
         "seven-year-old may love a Level 3 mystery read aloud, and a twelve-year-old may happily revisit a Level 2 favourite."),
        ("The questions.", "The three comprehension questions test real understanding of plot, character and cause. The reflection "
         "question is open and personal — best discussed, not marked. The creative activity needs only paper, pencil and household materials."),
        ("In the classroom.", "These stories work well for reader's theatre (dialogue-heavy ones), vocabulary harvests (pick five new "
         "words per story), translation comparison (older students), and story mapping (setting, problem, turning point, resolution). "
         "The twelve parts make natural monthly themes."),
        ("Content notes.", "Stories are family-friendly. Suspense stays gentle; there is no graphic violence, romance or horror. "
         "Older-level stories explore real emotions — grief, illness, loneliness, disability — with care and hope."),
    ]
    for a, b in guide:
        p = doc.add_paragraph()
        r = p.add_run(a + " "); r.bold = True
        p.add_run(b)
    lvl_rows = [
        ("Level", "Ages", "What it feels like", "Try starting with"),
        ("Level 2", "8–10", "Full plots, growing vocabulary, gentle twists", "Story 1 · Story 30"),
        ("Level 3", "10–12", "Layered mysteries, deeper feelings, longer arcs", "Story 35 · Story 88"),
        ("Level 4", "12–14", "Complex choices, reflective themes, richer prose", "Story 24 · Story 98"),
    ]
    t = doc.add_table(rows=len(lvl_rows), cols=4)
    t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(lvl_rows):
        for j, cell in enumerate(row):
            c = t.cell(i, j)
            c.text = cell
            for par in c.paragraphs:
                for r in par.runs:
                    r.font.size = Pt(9)
                    if i == 0:
                        r.font.bold = True
    doc.add_page_break()

    # ---- TOC field ----
    doc.add_heading("Table of Contents", level=1)
    p = doc.add_paragraph()
    p.add_run("Right-click and choose “Update Field” (or press F9) to fill in page numbers.")
    p.runs[0].font.size = Pt(9); p.runs[0].font.italic = True; p.runs[0].font.color.rgb = GRAY
    p = doc.add_paragraph()
    field(p, r'TOC \o "1-2" \h \z \u')
    doc.add_page_break()

    # ---- tracker ----
    doc.add_heading("My Reading Adventure Tracker", level=1)
    p = doc.add_paragraph("One square for every story you finish. Ten squares make a constellation; "
                          "a hundred make a galaxy.")
    p.runs[0].font.italic = True; p.runs[0].font.color.rgb = GRAY
    t = doc.add_table(rows=10, cols=10)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for n in range(1, 101):
        rr, cc = divmod(n - 1, 10)
        c = t.cell(rr, cc)
        c.text = f"{n:02d} ☐"
        for par in c.paragraphs:
            centered(par)
            for r in par.runs:
                r.font.size = Pt(9); r.font.bold = True; r.font.color.rgb = NAVY
    p = doc.add_paragraph()
    r = p.add_run("My reading promise: I will read ____ stories a week.")
    r.font.italic = True
    p = doc.add_paragraph(shape("میرا وعدہ: میں ہفتے میں ______ کہانیاں پڑھوں گا اور ہر کہانی کے بعد اپنا مربع رنگوں گا۔"))
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_ur(p, size=11)

    # ---- stories ----
    for pi, (code, name, rng) in enumerate(PART_INFO, start=1):
        hexc = CAT_HEX[code]
        doc.add_page_break()
        h = doc.add_heading(f"Part {pi} — {name}", level=1)
        for r in h.runs:
            r.font.color.rgb = RGBColor.from_string(hexc)
        p = doc.add_paragraph(f"Stories {rng}")
        p.runs[0].font.bold = True; p.runs[0].font.color.rgb = GRAY
        first, last = rng.split("–")
        for s in stories:
            if not (int(first) <= s["number"] <= int(last)):
                continue
            # story heading
            h = doc.add_heading(f"Story {s['number']} — {s['title_en']}", level=2)
            for r in h.runs:
                r.font.color.rgb = RGBColor.from_string(hexc)
            p = doc.add_paragraph()
            r = p.add_run(shape(s["title_ur"]))
            r.font.size = Pt(12); r.font.bold = True
            r.font.color.rgb = RGBColor.from_string(hexc)
            set_ur(p, size=12, bold=True)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            p = doc.add_paragraph()
            r = p.add_run(f"Level {s['level']}  ·  Ages {s['age']}  ·  {s['category_name']}")
            r.font.size = Pt(8.5); r.font.bold = True; r.font.color.rgb = GRAY
            par_border(p, color=hexc, size=8)
            # english body
            for para in s["body_en"].split("\n\n"):
                para = para.strip()
                if para:
                    doc.add_paragraph(para)
            # urdu body
            for para in s["body_ur"].split("\n\n"):
                para = para.strip()
                if para:
                    p = doc.add_paragraph(shape(para))
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    p.paragraph_format.space_after = Pt(8)
                    set_ur(p, size=11.5)
            # bilingual questions box
            t = doc.add_table(rows=1, cols=1)
            t.style = "Table Grid"
            cell = t.cell(0, 0)
            shade(cell, "FFF8EC")

            def label(en_t, ur_t):
                ph_ = cell.paragraphs[0] if not cell.paragraphs[0].runs and not cell.paragraphs[0].text else cell.add_paragraph()
                r = ph_.add_run(en_t); r.font.bold = True; r.font.size = Pt(9)
                r.font.color.rgb = RGBColor.from_string(hexc)
                pu = cell.add_paragraph(ur_t)
                pu.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                ru = pu.runs[0]
                ru.font.bold = True; ru.font.size = Pt(10)
                ru.font.color.rgb = RGBColor.from_string(hexc)
                set_ur(pu, size=10, bold=True)

            def pair(en_text, ur_text, italic=False, size=10):
                pq = cell.add_paragraph(en_text)
                for r in pq.runs:
                    r.font.size = Pt(size); r.font.italic = italic
                pu = cell.add_paragraph(ur_text)
                pu.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                ru = pu.runs[0]
                ru.font.size = Pt(11)
                set_ur(pu, size=11)

            UR_NUM = ["۱", "۲", "۳"]
            label("LET'S TALK ABOUT IT", "آئیے بات کریں")
            for i, q in enumerate(s["questions"]):
                pair(f"{i+1}. {q}", f"{UR_NUM[i]}. {s['questions_ur'][i]}")
            label("THINK DEEPER", "گہرائی میں سوچیں")
            pair(s["reflect"], s["reflect_ur"], italic=True)
            label("TRY IT YOURSELF", "خود آزمائیے")
            pair(s["activity"], s["activity_ur"])
            doc.add_paragraph()

    # ---- glossary ----
    doc.add_page_break()
    doc.add_heading("Little Glossary of Big Words", level=1)
    p = doc.add_paragraph("Words you will meet on your hundred adventures, in both languages.")
    p.runs[0].font.italic = True; p.runs[0].font.color.rgb = GRAY
    from build_book import GLOSSARY  # same tools/ dir; reuse identical glossary data
    t = doc.add_table(rows=len(GLOSSARY) + 1, cols=3)
    t.style = "Light Grid Accent 1"
    hdr = t.cell(0, 0).paragraphs[0]; hdr.add_run("Word").bold = True
    hdr = t.cell(0, 1).paragraphs[0]; hdr.add_run("What it means").bold = True
    hp = t.cell(0, 2).paragraphs[0]
    r = hp.add_run(shape("اردو")); r.bold = True; set_ur(hp, bold=True)
    for i, (w, d, u) in enumerate(GLOSSARY, start=1):
        c0 = t.cell(i, 0); c0.text = w
        for par in c0.paragraphs:
            for r in par.runs:
                r.font.size = Pt(9); r.bold = True
        c1 = t.cell(i, 1); c1.text = d
        for par in c1.paragraphs:
            for r in par.runs:
                r.font.size = Pt(9)
        c2 = t.cell(i, 2)
        par = c2.paragraphs[0]
        r = par.add_run(shape(u)); r.font.size = Pt(10)
        set_ur(par, size=10)

    # ---- closing ----
    doc.add_page_break()
    doc.add_heading("The Last Page Is a Door Left Open", level=1)
    for para in [
        "You have reached the hundredth door, and if you have been colouring your tracker, you know exactly "
        "what that feels like. But here is a secret: this book was never really about the hundred stories "
        "inside it. It was about the thousand stories you will carry out of it.",
        "You now know that mysteries reward the patient, that courage and fear can share the same heartbeat, "
        "that a garden can grow on the Moon and a friendship can survive three silent years. You know that "
        "cleverness is kinder than force, that listening is a kind of leadership, and that the letters moving "
        "on a page are not moving away from you — they are waiting for you to catch up.",
        "So keep going. Write the story that ends the unfinished book. Plant the tree you will never sit "
        "under. Say the apology you have been carrying. Learn the words in both your languages and use them gently.",
        "And when someone asks you what is behind the hundredth door, smile and tell them the truth: the reader.",
    ]:
        doc.add_paragraph(para)
    for para in [
        "تم سو واں دروازے تک پہنچ گئے ہو، اور اگر تم نے اپنا ٹریکر رنگا ہے تو تمہیں معلوم ہے کہ اس کا احساس کیسا ہوتا ہے۔ لیکن ایک راز سنیں: یہ کتاب کبھی اپنے اندر کی سو کہانیوں کے بارے میں نہیں تھی۔ یہ ہزار کہانیوں کے بارے میں تھی جو تم اس سے باہر لے جاؤ گے۔",
        "اب تم جانتے ہو کہ اسرار صابر لوگوں کے ساتھ رہتے ہیں، کہ حوصلہ اور خوف ایک ہی دھڑکن میں رہ سکتے ہیں، کہ چاند پر باغ اگ سکتا ہے اور دوستی تین خاموش سالوں سے زندہ رہ سکتی ہے۔ تم جانتے ہو کہ ذہانت طاقت سے زیادہ مہربان ہوتی ہے، کہ سننا بھی ایک قیادت ہے، اور کہ صفحے پر چلتے ہوئے حروف تم سے دور نہیں جا رہے — وہ تمہارا انتظار کر رہے ہیں کہ تم پہنچ جاؤ۔",
        "تو جاری رکھو۔ ادھوری کتاب کا اختتام لکھو۔ وہ درخت لگاؤ جس کے نیچے تم کبھی نہیں بیٹھو گے۔ وہ معافی کہو جو تم سالوں سے اپنے ساتھ لے کر گھوم رہے ہو۔ اپنی دونوں زبانوں کے الفاظ سیکھو اور انہیں نرمی سے استعمال کرو۔",
        "اور جب کوئی پوچھے کہ سو واں دروازے کے پیچھے کیا ہے، تو مسکرا کر سچ بتاؤ: قاری۔",
    ]:
        p = doc.add_paragraph(shape(para))
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        set_ur(p, size=11.5)

    # ---- acknowledgments ----
    doc.add_heading("Acknowledgments", level=1)
    for para in [
        "Every book is a team sport, even one written in a quiet room.",
        "Thank you to the open-source community whose generous tools made this edition possible: the ReportLab, "
        "python-docx, Pillow, arabic-reshaper and python-bidi projects, and the Python language itself. Thank you "
        "to the type designers and the Google Fonts library for Nunito, Fredoka and Noto Naskh Arabic, released "
        "under the SIL Open Font License so that every child's book can be beautiful.",
        "Thank you to the unnamed teachers who read drafts aloud to their classrooms, to the families who "
        "test-read bedtime batches, and to every young reader who asked for “one more story” — this book is an "
        "answer to that request, one hundred times over.",
        "And thank you — reader — for opening the doors.",
    ]:
        doc.add_paragraph(para)

    # ---- about ----
    doc.add_heading("About DigiNest", level=1)
    for para in [
        "DigiNest is a home for stories — a small digital nest where original children's books are hatched "
        "with care. We believe young readers deserve both wings: the wing of their own language and the wing "
        "of a second one, and that a good story can carry a child between two worlds without either one "
        "feeling foreign.",
        "Our books are written originally, edited carefully, and designed to be read on any screen or printed "
        "for any shelf. Every title is bilingual, every story complete, and every edition built with the hope "
        "that one line — somewhere in one hundred pages — will make a young reader look up and say, “What if?”",
        "100 Little Adventures is our flagship collection: one hundred doors, twelve rooms, two languages, and "
        "one hundred thousand ways to begin again.",
        "Stories that open young minds — that is the whole nest, built one book at a time.",
    ]:
        doc.add_paragraph(para)
    p = doc.add_paragraph(); centered(p)
    r = p.add_run("D I G I N E S T"); r.bold = True; r.font.color.rgb = GOLDC

    # document properties
    doc.core_properties.title = "100 Little Adventures — Bilingual English–Urdu Storybook"
    doc.core_properties.author = "DigiNest"
    doc.core_properties.subject = "100 original bilingual stories for young readers"

    OUT.mkdir(exist_ok=True)
    path = OUT / "100_Little_Adventures_Editable.docx"
    doc.save(str(path))
    print(f"DOCX saved -> {path} ({path.stat().st_size/1e6:.1f} MB)")


if __name__ == "__main__":
    main()
