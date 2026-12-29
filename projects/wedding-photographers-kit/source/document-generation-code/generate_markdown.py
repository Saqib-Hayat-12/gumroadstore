# -*- coding: utf-8 -*-
"""Generate master-content.md and quick-start-guide.md from the single source dataset."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import PRODUCT_META, DISCLAIMER_TEXT, QUICK_START_SECTIONS, ALL_CATEGORIES, get_all_templates

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONTENT_DIR = os.path.join(ROOT, "content")
os.makedirs(CONTENT_DIR, exist_ok=True)


def write_quick_start():
    lines = [
        f"# Quick-Start Guide — {PRODUCT_META['title']}",
        "",
        f"**Brand:** {PRODUCT_META['brand']}  ",
        f"**Subtitle:** {PRODUCT_META['subtitle']}  ",
        f"**Version:** {PRODUCT_META['version']} ({PRODUCT_META['year']})",
        "",
        "---",
        "",
    ]
    for sec in QUICK_START_SECTIONS:
        lines.append(f"## {sec['title']}")
        lines.append("")
        for p in sec.get("paragraphs", []):
            lines.append(p)
            lines.append("")
        for b in sec.get("bullets", []):
            lines.append(f"- {b}")
        if sec.get("bullets"):
            lines.append("")
    lines.extend([
        "---",
        "",
        "## Disclaimer",
        "",
        DISCLAIMER_TEXT,
        "",
    ])
    out = os.path.join(CONTENT_DIR, "quick-start-guide.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {out}")


def write_master_content():
    lines = [
        f"# {PRODUCT_META['title']}",
        f"### {PRODUCT_META['subtitle']}",
        "",
        f"**Brand:** {PRODUCT_META['brand']} | **Price:** {PRODUCT_META['price']} | "
        f"**Total Templates:** {PRODUCT_META['total_templates']} | **Categories:** {PRODUCT_META['total_categories']}",
        "",
        "---",
        "",
        "## Table of Contents",
        "",
    ]
    for cat in ALL_CATEGORIES:
        first_num = cat["templates"][0]["num"]
        last_num = cat["templates"][-1]["num"]
        lines.append(f"- **Category {cat['id']}: {cat['name']}** (Templates {first_num}–{last_num} · {len(cat['templates'])} templates)")
    lines.extend(["", "---", ""])

    for cat in ALL_CATEGORIES:
        lines.append(f"## Category {cat['id']}: {cat['name']}")
        lines.append(f"*{cat['description']}*")
        lines.append("")
        for t in cat["templates"]:
            lines.append(f"### Template {t['num']} — {t['title']}")
            lines.append(f"- **Situation:** {t['situation']}")
            lines.append(f"- **When to use:** {t['when_to_use']}")
            lines.append(f"- **Subject line:** `{t['subject']}`")
            lines.append("")
            lines.append("```text")
            lines.append(t["body"])
            lines.append("```")
            lines.append("")
            if t.get("alt_label") and t.get("alt_body"):
                lines.append(f"**{t['alt_label']}:**")
                lines.append(f"> {t['alt_body']}")
                lines.append("")
            lines.append(f"**Customization Note:** *{t['note']}*")
            lines.append("")
            lines.append("---")
            lines.append("")

    lines.append("## Quick-Reference Index by Situation")
    lines.append("")
    lines.append("| # | Situation / Template Title | Category |")
    lines.append("| :-: | :--- | :--- |")
    for cat, t in get_all_templates():
        lines.append(f"| {t['num']} | {t['title']} | {cat['name']} |")
    lines.extend(["", "---", "", "## Disclaimer", "", DISCLAIMER_TEXT, ""])

    out = os.path.join(CONTENT_DIR, "master-content.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {out}")


if __name__ == "__main__":
    write_quick_start()
    write_master_content()
