# The Mahjong Night Host

An Amazon KDP book + companion assets: a practical guide to planning, setting
up, and hosting a fun, beautiful, beginner-friendly American mahjong night.

> **Publishing status: draft, NOT published.** Approved author: Saqib Hayat. Publisher field: Independently published. Generated binary deliverables must be rebuilt from the updated source and verified before KDP submission. Market figures are reported indicators of event interest, not proof of book demand.

## Contents

- `build/` — manuscript source (`manuscript.md`) and Python build scripts:
  - `lib.py` — shared palette, metadata placeholders, markdown parser
  - `build_book.py` — generates `FINAL_BOOK.docx` + `FINAL_BOOK.pdf` (73-page interior)
  - `build_worksheets.py` — generates `COMPANION_WORKSHEETS.pdf` (11 printable worksheets)
  - `build_cover_v2.py` — generates `KDP_COVER.jpg` (1600×2400, exact 6:9)
  - `build_cover.py` — superseded cover (reference only)
  - `build_research.py` — generates `MARKET_RESEARCH_REPORT.pdf` + `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx`
- `output/` — the final deliverables:
  1. `FINAL_BOOK.docx` — DOCX interior (Word, live TOC field)
  2. `FINAL_BOOK.pdf` — interior PDF (6×9, 73 pages)
  3. `KDP_COVER.jpg` — cover (1600×2400)
  4. `COMPANION_WORKSHEETS.pdf` — 11 printable worksheets (letter size)
  5. `AMAZON_LISTING.txt` — listing description, positioning, pricing, selling points
  6. `KEYWORDS_AND_CATEGORIES.txt` — 7 backend keyword phrases, categories, BISAC
  7. `MARKET_RESEARCH_REPORT.pdf` — verdict, evidence, competitors, differentiation
  8. `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx` — 5-sheet data workbook
  9. `QUALITY_ASSURANCE_REPORT.txt` — full QA results
  - plus `CHANGELOG.md` (change log of the latest rebuild)
  - plus `assets/` — interior sample pages (real renders of the final PDF)

## Rebuild

A GitHub Actions workflow (`.github/workflows/mahjong-build.yml`) rebuilds and validates the publication binaries on pushes to the finalization branch. Its ZIP artifact is retained for seven days.


```bash
cd build
python3 build_book.py        # book DOCX + PDF (run first)
python3 build_worksheets.py  # 11-worksheet PDF
python3 build_cover_v2.py    # cover JPG
python3 build_research.py    # research PDF + XLSX (after book)
```

Requires: python-docx, reportlab, Pillow, openpyxl, pymupdf (all free; PyPI).
