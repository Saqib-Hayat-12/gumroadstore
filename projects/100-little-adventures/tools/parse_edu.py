#!/usr/bin/env python3
"""Merge handwritten Urdu educational-content translations (content/edu_ur_*.txt)
into content/stories.json.

Adds per story:
    questions_ur : list of exactly 3 strings
    reflect_ur   : string
    activity_ur  : string

Source format per file (one or more blocks):
    ===EDU <N>===
    Q1: ...
    Q2: ...
    Q3: ...
    REFLECT: ...
    ACTIVITY: ...
    ===END===

Validation:
    * every story 1..100 present exactly once
    * every block has Q1,Q2,Q3, REFLECT, ACTIVITY
    * no empty/short lines, no ASCII-only Urdu lines
    * stories.json keeps its original EN fields untouched
Run:  .venv/bin/python tools/parse_edu.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
STORIES = CONTENT / "stories.json"

BLOCK_RE = re.compile(r"===EDU\s+(\d+)===\s*(.*?)===END===", re.S)


def parse_blocks(text):
    """Return {number: {"questions": [q1,q2,q3], "reflect": ..., "activity": ...}}."""
    out = {}
    for m in BLOCK_RE.finditer(text):
        num = int(m.group(1))
        body = m.group(2).strip("\n")
        fields = {}
        for line in body.splitlines():
            line = line.strip()
            if not line:
                continue
            key, sep, val = line.partition(":")
            if not sep:
                raise ValueError(f"EDU {num}: bad line (no colon): {line!r}")
            key = key.strip().upper()
            if key in fields:
                raise ValueError(f"EDU {num}: duplicate field {key}")
            fields[key] = val.strip()
        missing = [k for k in ("Q1", "Q2", "Q3", "REFLECT", "ACTIVITY") if k not in fields]
        if missing:
            raise ValueError(f"EDU {num}: missing fields {missing}")
        qs = [fields["Q1"], fields["Q2"], fields["Q3"]]
        for label, val in [("Q1", qs[0]), ("Q2", qs[1]), ("Q3", qs[2]),
                           ("REFLECT", fields["REFLECT"]), ("ACTIVITY", fields["ACTIVITY"])]:
            if len(val) < 15:
                raise ValueError(f"EDU {num}: {label} too short: {val!r}")
            urdu_chars = sum(1 for ch in val if "\u0600" <= ch <= "\u06ff")
            if urdu_chars < len(val) * 0.5:
                raise ValueError(f"EDU {num}: {label} not mostly Urdu: {val!r}")
        if num in out:
            raise ValueError(f"EDU {num}: duplicate block")
        out[num] = {"questions": qs, "reflect": fields["REFLECT"],
                    "activity": fields["ACTIVITY"]}
    return out


def main():
    blocks = {}
    files = sorted(CONTENT.glob("edu_ur_*.txt"))
    if not files:
        sys.exit("no edu_ur_*.txt files found")
    for path in files:
        text = path.read_text(encoding="utf-8")
        try:
            parsed = parse_blocks(text)
        except ValueError as e:
            sys.exit(f"{path.name}: {e}")
        dup = set(parsed) & set(blocks)
        if dup:
            sys.exit(f"{path.name}: stories {sorted(dup)} already parsed elsewhere")
        blocks.update(parsed)
        print(f"{path.name}: {len(parsed)} blocks ({min(parsed)}-{max(parsed)})")

    missing = [n for n in range(1, 101) if n not in blocks]
    extra = [n for n in blocks if n < 1 or n > 100]
    if missing:
        sys.exit(f"MISSING URDU EDU for stories: {missing}")
    if extra:
        sys.exit(f"unexpected story numbers: {extra}")

    stories = json.loads(STORIES.read_text(encoding="utf-8"))
    changed = 0
    for s in stories:
        num = int(s["number"])
        b = blocks[num]
        s["questions_ur"] = b["questions"]
        s["reflect_ur"] = b["reflect"]
        s["activity_ur"] = b["activity"]
        changed += 1

    STORIES.write_text(json.dumps(stories, ensure_ascii=False, indent=1),
                       encoding="utf-8")
    print(f"merged URDU edu into {changed}/{len(stories)} stories -> {STORIES.name}")


if __name__ == "__main__":
    main()
