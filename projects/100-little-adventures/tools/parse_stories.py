#!/usr/bin/env python3
"""Parse batch story files into content/stories.json with QA checks.

Format per story:
===STORY N===
TITLE_EN: ...
TITLE_UR: ...
CATEGORY: CODE
AGE: a-b
LEVEL: n
---EN---
(body)
---UR---
(body)
---Q---
q1
q2
q3
---REFLECT---
(text)
---ACTIVITY---
(text)
===END===
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = CONTENT / "stories.json"

REQUIRED_TAGS = ["TITLE_EN:", "TITLE_UR:", "CATEGORY:", "AGE:", "LEVEL:",
                 "---EN---", "---UR---", "---Q---", "---REFLECT---",
                 "---ACTIVITY---", "===END==="]

CATEGORY_NAMES = {
    "ADV": "Exciting Adventures and Exploration",
    "MYS": "Mysteries, Secrets and Puzzles",
    "SCI": "Science Fiction, Robots and Future Technology",
    "FAN": "Fantasy, Magic and Imaginary Worlds",
    "FRI": "Friendship, Family and Relationships",
    "COU": "Courage, Challenges and Resilience",
    "NAT": "Science, Nature and Discovery",
    "HIS": "Historical and Cultural Adventures",
    "ENV": "Environmental Problems and Solutions",
    "LEA": "Leadership, Responsibility and Difficult Choices",
    "HUM": "Humor, Cleverness and Unexpected Situations",
    "INS": "Inspiring Real-Life-Style Fiction and Personal Growth",
}

CATEGORY_UR = {
    "ADV": "مہم جوئی اور دریافت",
    "MYS": "اسرار، راز اور پہیلیاں",
    "SCI": "سائنس فکشن، روبوٹس اور مستقبل کی ٹیکنالوجی",
    "FAN": "فنتاسی، جادو اور تخیل کی دنیائیں",
    "FRI": "دوستی، خاندان اور رشتے",
    "COU": "حوصلہ، چیلنجز اور ثابت قدمی",
    "NAT": "سائنس، فطرت اور دریافت",
    "HIS": "تاریخی اور ثقافتی مہم جوئی",
    "ENV": "ماحولیاتی مسائل اور حل",
    "LEA": "قیادت، ذمہ داری اور مشکل فیصلے",
    "HUM": "مزاح، ذہانت اور غیر متوقع صورت حال",
    "INS": "حقیقی زندگی سے متاثر کہانیاں اور ذاتی ترقی",
}

LEVEL_DESC = {
    1: ("Level 1 · Early Independent", "Ages 6-8", "Simple sentences, short paragraphs, big ideas in small packages."),
    2: ("Level 2 · Developing", "Ages 8-10", "Growing confidence, richer vocabulary, complete plot arcs."),
    3: ("Level 3 · Confident Middle-Grade", "Ages 10-12", "Longer chapters, layered plots, deeper emotions."),
    4: ("Level 4 · Older Young Readers", "Ages 12-14", "Complex themes, nuanced characters, mature (age-appropriate) dilemmas."),
    5: ("Level 5 · Teens", "Ages 14-16", "Young-adult voice with reflective, thought-provoking depth."),
}


def parse_file(path: Path):
    raw = path.read_text(encoding="utf-8")
    stories = []
    for block in raw.split("===STORY ")[1:]:
        head, _, rest = block.partition("===")
        num = int(head.strip())
        s = {"number": num, "source_file": path.name}
        for tag in REQUIRED_TAGS:
            if tag not in rest:
                raise ValueError(f"{path.name} story {num}: missing {tag}")
        s["title_en"] = _field(rest, "TITLE_EN")
        s["title_ur"] = _field(rest, "TITLE_UR")
        s["category"] = _field(rest, "CATEGORY")
        s["age"] = _field(rest, "AGE")
        s["level"] = int(_field(rest, "LEVEL"))
        s["body_en"] = _section(rest, "---EN---", "---UR---").strip()
        s["body_ur"] = _section(rest, "---UR---", "---Q---").strip()
        qtext = _section(rest, "---Q---", "---REFLECT---")
        s["questions"] = [l.strip() for l in qtext.splitlines() if l.strip()]
        s["reflect"] = _section(rest, "---REFLECT---", "---ACTIVITY---").strip()
        s["activity"] = _section(rest, "---ACTIVITY---", "===END===").strip()
        s["category_name"] = CATEGORY_NAMES[s["category"]]
        s["category_ur"] = CATEGORY_UR[s["category"]]
        lvl = LEVEL_DESC.get(s["level"])
        s["level_label"] = lvl[0] if lvl else f"Level {s['level']}"
        s["level_ages"] = lvl[1] if lvl else ""
        stories.append(s)
    return stories


def _field(text: str, tag: str) -> str:
    m = re.search(rf"^{re.escape(tag)}:\s*(.+)$", text, re.MULTILINE)
    if not m:
        raise ValueError(f"missing field {tag}")
    return m.group(1).strip()


def _section(text: str, start: str, end: str) -> str:
    m = re.search(re.escape(start) + r"\n(.*?)(?=" + re.escape(end) + ")", text, re.DOTALL)
    if not m:
        raise ValueError(f"missing section {start}")
    return m.group(1)


def qa(stories):
    problems = []
    nums = [s["number"] for s in stories]
    if nums != sorted(nums):
        problems.append("story numbers not sorted")
    if nums != list(range(1, len(stories) + 1)):
        problems.append("story numbers not sequential from 1")
    if len(set(t["title_en"] for t in stories)) != len(stories):
        problems.append("duplicate English titles")
    if len(set(t["title_ur"] for t in stories)) != len(stories):
        problems.append("duplicate Urdu titles")
    for s in stories:
        if len(s["questions"]) != 3:
            problems.append(f"S{s['number']}: expected 3 questions, got {len(s['questions'])}")
        if not s["reflect"]:
            problems.append(f"S{s['number']}: empty reflect")
        if not s["activity"]:
            problems.append(f"S{s['number']}: empty activity")
        urdu_chars = sum(1 for ch in s["body_ur"] if "\u0600" <= ch <= "\u06FF")
        if urdu_chars < 200:
            problems.append(f"S{s['number']}: Urdu body too short ({urdu_chars} chars)")
        en_words = len(s["body_en"].split())
        if en_words < 100:
            problems.append(f"S{s['number']}: English body too short ({en_words} words)")
        if s["category"] not in CATEGORY_NAMES:
            problems.append(f"S{s['number']}: unknown category {s['category']}")
    return problems


def main():
    stories = []
    for f in sorted(CONTENT.glob("batch_*.txt")):
        stories.extend(parse_file(f))
    stories.sort(key=lambda s: s["number"])
    problems = qa(stories)
    stats = {
        "count": len(stories),
        "categories": {},
        "levels": {},
        "en_words": sum(len(s["body_en"].split()) for s in stories),
    }
    for s in stories:
        stats["categories"][s["category"]] = stats["categories"].get(s["category"], 0) + 1
        stats["levels"][s["level"]] = stats["levels"].get(s["level"], 0) + 1
    if problems:
        print("QA PROBLEMS:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    OUT.write_text(json.dumps(stories, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK: {stats['count']} stories parsed -> {OUT}")
    print(f"Categories: {stats['categories']}")
    print(f"Levels: {stats['levels']}")
    print(f"English word count total: {stats['en_words']}")


if __name__ == "__main__":
    main()
