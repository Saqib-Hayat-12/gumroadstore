# 100 Little Adventures — Bilingual English–Urdu Storybook

**Publisher:** DigiNest · **Subtitle:** 100 Original Stories of Adventure, Mystery, Imagination, Courage & Discovery · **Format:** Digital bilingual (English–Urdu) · **Ages:** 8–14 (Levels 2–4; read-aloud band from age 6) · **Edition:** First Digital Edition, December 2026

---

## 📦 Final Deliverables (`output/`)

| File | What it is | Size |
|---|---|---|
| `100_Little_Adventures_Bilingual.pdf` | The complete formatted book — cover, front matter, TOC, 12 themed parts, **100 bilingual stories** (full English + full Urdu each) with a **bilingual comprehension box** (3 comprehension questions + 1 reflection prompt + 1 creative activity, each in English AND Urdu) per story, glossary, reading tracker, closing matter, back cover. A4, 226 pages, embedded fonts, clickable bookmarks + TOC. | ≈2.5 MB |
| `100_Little_Adventures_Editable.docx` | The same complete manuscript in Microsoft Word format with proper Heading 1/2 structure, RTL Urdu paragraphs, tables, footer page-number field, and a Word TOC field (right-click → *Update Field* to fill page numbers). Comprehension boxes are bilingual (EN + UR). For editing, excerpting and re-formatting. | ≈0.2 MB |
| `100_Little_Adventures_Cover.png` | Front cover, 1810×2560 px (exact A4 ratio), original artwork, no text-on-image licensing issues (all type composed in-design). | ≈5 MB |
| `100_Little_Adventures_Back_Cover.png` | Matching back cover, 1810×2560 px, with blurb, feature list and Urdu strip. | ≈3.2 MB |
| `Product_Description.txt` | Store-ready sales copy: hook, contents, features, audience, file list, honest notes. | 5 KB |
| `Quality_Assurance_Report.md` | Full QA record: story inventory, category distribution, editorial + bilingual checks, technical verification (34/34 automated checks), disclosed limitations. | 9 KB |
| `README.md` | This file — complete file guide and verification information. | 4 KB |
| `QA_SUMMARY.txt` | Raw output of the final automated QA run (34/34 PASS). | 2 KB |

All files are final versions. Every file is well under the 25 MB per-file upload limit.

## 🔍 How the book is organized

- **12 themed parts × 100 stories** — Adventures (1–10), Mysteries (11–20), Sci-Fi (21–28), Fantasy (29–38), Friendship & Family (39–48), Courage (49–57), Science & Nature (58–66), History & Culture (67–74), Environment (75–81), Leadership & Choices (82–88), Humor (89–95), Inspiring & Personal Growth (96–100).
- **Every story**: number badge, English title, Urdu title (RTL), level + age + category meta line, complete English text, complete Urdu text, bilingual questions box (3 comprehension + 1 reflection + 1 activity, each in English and Urdu).
- **Levels**: three levels are used — L2 (8–10, 45 stories), L3 (10–12, 43), L4 (12–14, 12) — documented with example stories in the parent guide.
- **Navigation**: PDF outline (12 parts + 100 stories), dotted TOC with page numbers, running headers naming the current part, folio numbers on every page except covers.

## 🧪 Verification — how to confirm the product is complete

1. **Automated:** run `tools/qa_check.py` (needs Python 3.11+ with `python-docx`, `pypdfium2`, `pypdf`, `pillow`). It re-checks story counts, sequence, Urdu completeness per story, bilingual Q&A boxes in the PDF and DOCX, PDF outlines, embedded fonts, blank pages, DOCX structure, RTL markup, ZIP integrity and cover dimensions — 34 checks, all must pass (current status: **34/34 PASS**, see `output/QA_SUMMARY.txt`).
2. **Rebuild from source** (optional):
   ```
   python tools/parse_stories.py    # content/batch_*.txt -> content/stories.json
   python tools/parse_edu.py        # content/edu_ur_*.txt -> Urdu edu fields in stories.json
   python tools/build_cover.py      # -> output/*_Cover.png, *_Back_Cover.png
   python tools/build_book.py       # -> output/100_Little_Adventures_Bilingual.pdf
   python tools/build_docx.py       # -> output/100_Little_Adventures_Editable.docx
   python tools/qa_check.py         # -> output/QA_SUMMARY.txt
   ```
3. **In Word:** open the DOCX and allow field update; the TOC fills with page numbers.
4. **Visual spot-check:** open the PDF and view pages 1 (cover), 2–3 (title/copyright), 8 (parent guide), 9 (TOC), 13 (tracker), 14 (part divider), 15 (story 1 English), 16 (story 1 Urdu + bilingual Q&A box), 220 (glossary), 222 (closing), 226 (back cover).

## 📁 Source layout (for future edits)

```
100-little-adventures/
├── PLAN.md                  # production plan (category/level targets, pipeline)
├── content/
│   ├── batch_01..12.txt     # all 100 stories, bilingual, custom delimited format
│   ├── edu_ur_01..11.txt    # Urdu translations of all educational content (hand-edited)
│   └── stories.json         # parsed story data incl. bilingual edu fields (generated)
├── assets/
│   ├── art/                 # original cover art + JPEG embeds (generated)
│   └── fonts/               # OFL fonts (Nunito, Fredoka, Noto Naskh Arabic, Nastaliq, DejaVu)
│       └── static/          # static font instances (generated from variable fonts)
├── tools/                   # build pipeline (see verification above)
├── qa/render/               # page renders used during visual QA
└── output/                  # FINAL DELIVERABLES ONLY
```

Story source format is documented in `tools/parse_stories.py`; the Urdu educational-content format in `tools/parse_edu.py`. To edit a story: change the text in the relevant `content/batch_NN.txt` (or `edu_ur_NN.txt` for its Urdu questions), re-run the 6 pipeline commands, and re-run QA.

## 🅰️ Fonts & licensing

- **English:** Nunito™ (body), Fredoka™ (headings) — SIL Open Font License 1.1.
- **Urdu:** Noto Naskh Arabic™ — SIL OFL 1.1. Chosen over Noto Nastaliq Urdu because the production environment lacks an OpenType shaping engine (raqm/harfbuzz); Naskh ships complete Arabic presentation forms and renders Urdu correctly everywhere, while Nastaliq requires live shaping. Documented on the copyright page.
- All fonts are free for commercial use and embedded (subset) in the PDF, which the OFL explicitly permits.

## ✅ Originality statement

All 100 stories, all Urdu translations, all questions/activities, the cover artwork and the interior design were created originally for this edition. No copyrighted books, films, games or characters were copied, adapted or referenced. Historical/real-world settings are imaginative fiction inspired by general history and culture, not factual accounts. No fabricated citations or claimed real events appear anywhere.

**DigiNest — Stories that open young minds.**
