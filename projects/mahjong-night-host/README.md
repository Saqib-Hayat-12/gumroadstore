# The Mahjong Night Host

An Amazon KDP ebook + companion assets: a practical guide to planning, setting
up, and hosting a fun, beautiful, beginner-friendly American mahjong night.

## Contents

- `build/` — manuscript source (`manuscript.md`) and Python build scripts:
  - `lib.py` — shared palette, metadata, markdown parser
  - `build_book.py` — generates `FINAL_BOOK.docx` + `FINAL_BOOK.pdf`
  - `build_worksheets.py` — generates `COMPANION_WORKSHEETS.pdf`
  - `build_cover.py` / `build_cover_v2.py` — generates `KDP_COVER.jpg` and
    interior sample pages
  - `build_research.py` — generates `MARKET_RESEARCH_REPORT.pdf` and
    `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx`
- `output/` — the 9 final deliverables:
  1. `FINAL_BOOK.docx`
  2. `FINAL_BOOK.pdf`
  3. `KDP_COVER.jpg`
  4. `COMPANION_WORKSHEETS.pdf`
  5. `AMAZON_LISTING.txt`
  6. `KEYWORDS_AND_CATEGORIES.txt`
  7. `MARKET_RESEARCH_REPORT.pdf`
  8. `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx`
  9. `QUALITY_ASSURANCE_REPORT.txt`
  - plus interior sample pages in `output/assets/`

## Rebuild

```bash
cd build
python3 build_book.py        # book DOCX + PDF
python3 build_worksheets.py  # worksheets PDF
python3 build_cover_v2.py    # cover JPG
python3 build_research.py    # research PDF + XLSX
```

Requires: python-docx, reportlab, Pillow, openpyxl, pypdf (all free).
