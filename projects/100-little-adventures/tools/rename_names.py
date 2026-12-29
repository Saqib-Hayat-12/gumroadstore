#!/usr/bin/env python3
"""Literary-review fix: make character names unique across the 100 stories.

Common Pakistani first names had been reused as protagonists in several
stories (e.g. Zainab led 4 stories, Sana 3, Bilal 3...). For each duplicate
name the EARLIEST story keeps it; later stories get a fresh, culturally
natural name that is used nowhere else in the book. Plots, events and
relationships are untouched — only the name tokens change (EN + UR, bodies,
titles if any, and educational content).

Replacements are applied to:
  * content/batch_*.txt   (EN + UR story text and EN questions/reflect/activity)
  * content/edu_ur_*.txt  (Urdu educational content)
Re-run tools/parse_stories.py and tools/parse_edu.py afterwards to rebuild
content/stories.json, then rebuild the PDF/DOCX and re-run tools/qa_check.py.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

# Arabic letter classes for safe word-boundary checks on Urdu text
B = "\u0621-\u063A\u0641-\u064A\u066E-\u06D3\u0671-\u06BF"          # letters
A = B + "\u064B-\u0655\u0670"                                       # letters + marks

# story number -> [(en_from, en_to, ur_from, ur_to), ...]
RENAMES = {
    5:  [("Iqra", "Huma", "اقرا", "ہما")],
    8:  [("Rahim", "Karim", "رحیم", "کریم")],
    11: [("Sana", "Tehmina", "ثنا", "تہمینہ"), ("Ali", "Abdullah", "علی", "عبداللہ")],
    13: [("Laila", "Farah", "لیلیٰ", "فرح")],
    15: [("Sana", "Maha", "ثنا", "ماہا")],
    17: [(None, None, "عمران", "عمر")],          # EN-UR mismatch fix in edu UR only
    19: [("Daniyal", "Noaman", "دانیال", "نعمان")],
    21: [("Sana", "Hiba", "ثنا", "ہبہ")],
    22: [("Aisha", "Mariam", "عائشہ", "مریم")],
    25: [("Bilal", "Taimur", "بلال", "تیمور")],
    27: [("Sara", "Anosha", "سارا", "انوشا")],
    35: [("Zainab", "Sawera", "زینب", "سویرا")],
    37: [("Bilal", "Farhad", "بلال", "فرہاد")],
    38: [("Mahnoor", "Hooriya", "مہ نور", "حوریہ")],
    39: [("Yusuf", "Kamran", "یوسف", "کمران")],
    41: [("Sana", "Zunaira", "ثنا", "زنیرا"), ("Ayesha", "Arwa", "عائشہ", "اروا")],
    42: [("Bilal", "Zohaib", "بلال", "زوہیب")],
    43: [("Sara", "Zohra", "سارا", "زہرا"), ("Amina", "Naila", "آمنہ", "نائلہ")],
    44: [("Mahnoor", "Samreen", "مہ نور", "سمرین")],
    45: [("Zara", "Laiba", "زارا", "لائبہ"), ("Ali", "Mani", "علی", "مانی")],
    46: [("Tariq", "Saad", "طارق", "سعد")],
    47: [("Aisha", "Kiran", "عائشہ", "کرن")],
    48: [("Zainab", "Rimsha", "زینب", "رمشا")],
    53: [("Zoya", "Mehreen", "زویا", "محرین")],
    54: [("Ayesha", "Zeba", "عائشہ", "زیبا"), ("Hina", "Shaista", "حنا", "شائستہ")],
    56: [("Bilal", "Fahad", "بلال", "فہد")],
    57: [("Sana", "Aleeza", "ثنا", "الیزہ")],
    62: [("Noor", "Bisma", "نور", "بسما")],
    63: [("Hamza", "Rehan", "حمزہ", "ریحان")],
    67: [("Layla", "Sahar", "لیلا", "سحر")],
    69: [("Yusuf", "Ismail", "یوسف", "اسماعیل")],
    74: [("Tariq", "Taha", "طارق", "طہ")],
    75: [("Hina", "Saima", "حنا", "سائمہ")],
    80: [("Zara", "Warda", "زارا", "وردہ")],
    82: [("Bilal", "Shoaib", "بلال", "شوہیب"), ("Sameer", "Salman", "سمیر", "سلمان")],
    86: [("Zoya", "Rida", "زویا", "ردا"), ("Ahmed", "Faisal", "احمد", "فیصل")],
    88: [("Bilal", "Shahzaib", "بلال", "شاہ زیب"), ("Sana", "Nashwa", "ثنا", "نشوہ"),
         ("Fatima", "Sajida", "فاطمہ", "ساجدہ"), ("Omar", "Naveed", "عمر", "نوید")],
    92: [("Ahmed", "Raza", "احمد", "رضا")],
    93: [("Danish", "Tashfeen", "دانش", "تشفین"), (None, None, "ڈینش", "تشفین")],
    94: [("Areeba", "Mehvish", "اریبہ", "مہوش")],
    96: [("Zainab", "Nayab", "زینب", "نایاب")],
    98: [("Hamza", "Burhan", "حمزہ", "برہان"), ("Sameer", "Waleed", "سمیر", "ولید")],
    99: [("Sana", "Mina", "ثنا", "مینا"), ("Ali", "Talha", "علی", "طلحہ")],
}


def ur_pattern(word):
    return re.compile("(?<![" + B + "])" + re.escape(word) + "(?![" + A + "])")


def en_pattern(word):
    return re.compile(r"\b" + re.escape(word) + r"\b")


def apply_renames(text, renames, ur_only=False):
    """Apply renames. Returns (new_text, report list of (from,to,count))."""
    report = []
    for en_from, en_to, ur_from, ur_to in renames:
        if not ur_only and en_from:
            text, n = en_pattern(en_from).subn(en_to, text)
            report.append((en_from, en_to, n))
        if ur_from:
            text, n = ur_pattern(ur_from).subn(ur_to, text)
            report.append((ur_from, ur_to, n))
    return text, report


def main():
    # --- batch files: replace inside each story block ---
    total = 0
    for path in sorted(CONTENT.glob("batch_*.txt")):
        text = path.read_text(encoding="utf-8")
        blocks = list(re.finditer(r"===STORY (\d+)===.*?===END===", text, re.S))
        if not blocks:
            continue
        out, pos, changed = [], 0, False
        for m in blocks:
            num = int(m.group(1))
            out.append(text[pos:m.start()])
            if num in RENAMES:
                new, rep = apply_renames(m.group(0), RENAMES[num])
                for frm, to, n in rep:
                    if n:
                        print(f"{path.name} story {num}: {frm} -> {to} ({n}x)")
                        total += n
                if rep:
                    changed = True
                out.append(new)
            else:
                out.append(m.group(0))
            pos = m.end()
        out.append(text[pos:])
        if changed:
            path.write_text("".join(out), encoding="utf-8")

    # --- edu_ur files: replace inside each EDU block (Urdu only) ---
    for path in sorted(CONTENT.glob("edu_ur_*.txt")):
        text = path.read_text(encoding="utf-8")
        blocks = list(re.finditer(r"===EDU (\d+)===.*?===END===", text, re.S))
        if not blocks:
            continue
        out, pos, changed = [], 0, False
        for m in blocks:
            num = int(m.group(1))
            out.append(text[pos:m.start()])
            if num in RENAMES:
                new, rep = apply_renames(m.group(0), RENAMES[num], ur_only=True)
                for frm, to, n in rep:
                    if n:
                        print(f"{path.name} EDU {num}: {frm} -> {to} ({n}x)")
                        total += n
                out.append(new)
                changed = True
            else:
                out.append(m.group(0))
            pos = m.end()
        out.append(text[pos:])
        if changed:
            path.write_text("".join(out), encoding="utf-8")

    print(f"\nTotal replacements: {total}")


if __name__ == "__main__":
    main()
