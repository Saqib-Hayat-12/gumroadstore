# 100 Little Adventures — Project Plan

**Publisher:** DigiNest
**Title:** 100 Little Adventures
**Subtitle:** 100 Original Stories of Adventure, Mystery, Imagination, Courage & Discovery
**Format:** Bilingual English–Urdu digital storybook

## Category Distribution (100 stories)

| # | Category | Code | Count | Story Nos. |
|---|----------|------|-------|-----------|
| 1 | Exciting Adventures and Exploration | ADV | 10 | 1–10 |
| 2 | Mysteries, Secrets and Puzzles | MYS | 10 | 11–20 |
| 3 | Science Fiction, Robots and Future Technology | SCI | 8 | 21–28 |
| 4 | Fantasy, Magic and Imaginary Worlds | FAN | 10 | 29–38 |
| 5 | Friendship, Family and Relationships | FRI | 10 | 39–48 |
| 6 | Courage, Challenges and Resilience | COU | 9 | 49–57 |
| 7 | Science, Nature and Discovery | NAT | 9 | 58–66 |
| 8 | Historical and Cultural Adventures | HIS | 8 | 67–74 |
| 9 | Environmental Problems and Solutions | ENV | 7 | 75–81 |
| 10 | Leadership, Responsibility and Difficult Choices | LEA | 7 | 82–88 |
| 11 | Humor, Cleverness and Unexpected Situations | HUM | 7 | 89–95 |
| 12 | Inspiring Real-Life-Style Fiction and Personal Growth | INS | 5 | 96–100 |
| | **Total** | | **100** | |

## Reading Levels
- **Level 1** — Ages 6–8 · Early independent readers
- **Level 2** — Ages 8–10 · Developing readers
- **Level 3** — Ages 10–12 · Confident middle-grade readers
- **Level 4** — Ages 12–14 · Older young readers
- **Level 5** — Ages 14–16 · Teenagers

## Content format (content/batch_NN.txt)
Custom delimited format, parsed by build/parse_stories.py into content/stories.json.

## Build pipeline (tools/)
1. `tools/parse_stories.py` — parse batch files → stories.json (+ QA checks)
2. `tools/build_book.py` — stories.json → PDF (reportlab)
3. `tools/build_docx.py` — stories.json → DOCX (python-docx)
4. `tools/build_cover.py` — front + back cover PNG (Pillow)
5. `tools/qa_check.py` — automated completeness/consistency checks (30 checks → output/QA_SUMMARY.txt)

STATUS: COMPLETE (final revision) — 100/100 stories, fully bilingual educational content
(EN+UR questions/reflection/activity for every story), name-uniqueness revision applied
(543 renames), corrected 3-level guide table; PDF (226 pp) + DOCX + covers + description
+ QA report + README delivered in output/. QA: 34/34 PASS.

## Fonts (all OFL-licensed, embedded in PDF)
- Fredoka (headings), Nunito (English body), Noto Nastaliq Urdu (Urdu), Noto Naskh Arabic (Urdu alt)
