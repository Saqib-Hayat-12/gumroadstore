# The Mahjong Night Host

An Amazon KDP book + companion assets: a practical guide to planning, setting
up, and hosting a fun, beautiful, beginner-friendly American mahjong night.

> **Publishing status: draft, NOT published.** Approved author: **Saqib Hayat**.
> Publisher: **Independently published**. Copyright 2026. Do not publish or
> submit until the KDP live previewer passes and the owner confirms the book
> is ready. No Amazon publication date is claimed — that is assigned by KDP.
> Market figures are reported indicators of event interest, not proof of book
> demand; all market evidence is labeled as reported figures.

## Contents

- `build/` — manuscript source (`manuscript.md`) and Python build scripts:
  - `lib.py` — shared palette, approved metadata (Saqib Hayat / Independently published / 2026), markdown parser
  - `build_book.py` — generates `FINAL_BOOK.docx` + `FINAL_BOOK.pdf` (73-page interior, 6×9)
  - `build_worksheets.py` — generates `COMPANION_WORKSHEETS.pdf` (11 printable worksheets, 12 pages)
  - `build_cover_v2.py` — generates `KDP_COVER.jpg` (front cover, 1600×2400, exact 6:9)
  - `build_wrap_cover.py` — generates `KDP_WRAP_COVER.jpg` (paperback wrap: front+spine+back, 300 DPI) + `KDP_WRAP_COVER_SPECS.txt`
  - `build_research.py` — generates `MARKET_RESEARCH_REPORT.pdf` (2 pages) + `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx` (5 sheets)
  - `build/build_cover.py` — superseded cover builder (reference only, not the production path)
- `output/` — the final deliverables:
  1. `FINAL_BOOK.pdf` — interior PDF (73 pages, 6×9 trim, verified TOC)
  2. `FINAL_BOOK.docx` — DOCX interior (Word, live TOC field, core properties)
  3. `KDP_COVER.jpg` — front cover (1600×2400)
  4. `KDP_WRAP_COVER.jpg` + `KDP_WRAP_COVER_SPECS.txt` — paperback wrap (3805×2775 px, 300 DPI, estimated spine — VERIFY in KDP)
  5. `COMPANION_WORKSHEETS.pdf` — 11 printable worksheets (letter size, 12 pages)
  6. `AMAZON_LISTING.txt` — listing description, positioning, pricing, selling points
  7. `KEYWORDS_AND_CATEGORIES.txt` — 7 backend keyword phrases, categories, BISAC
  8. `MARKET_RESEARCH_REPORT.pdf` — verdict, evidence, competitors, differentiators, sources
  9. `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx` — 5-sheet data workbook
  10. `QUALITY_ASSURANCE_REPORT.txt` — full QA results (see file)
  - plus `CHANGELOG.md` and `assets/` (interior sample pages from the final PDF)

## Rebuild

```bash
cd build
python3 build_book.py        # book DOCX + PDF (run first)
python3 build_worksheets.py  # 11-worksheet PDF
python3 build_cover_v2.py    # front cover JPG
python3 build_wrap_cover.py  # paperback wrap JPG + spec (after book)
python3 build_research.py    # research PDF + XLSX
```

Requires: python-docx, reportlab, Pillow, openpyxl, pymupdf (all free; PyPI).

## CI

`.github/workflows/mahjong-build.yml` rebuilds and verifies the publication
binaries on pushes to `finalize-mahjong-night-host` and `arena/278f6003-gumroadstore`
(path-filtered to `build/**`). The verify step asserts the 73-page interior,
1600×2400 front cover, approved author present in the interior, and no
`[Your Name]`/`[Your Imprint]` placeholders. The wrap cover estimate must still
be verified in KDP's live previewer — CI is not a KDP validation tool.
