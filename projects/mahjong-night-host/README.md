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
  - `build_book.py` — generates `FINAL_BOOK.docx` + `FINAL_BOOK.pdf` (71-page interior, 6×9; DOCX has a visible static contents page of clickable internal links + unique bookmarks, no field codes)
  - `build_epub.py` — generates `KINDLE_EBOOK.epub` (EPUB 3 ebook: EPUB3 nav TOC declared with `properties="nav"`, NCX mirror with plain `src` + OPF-matched `dtb:uid` + `playOrder`, visible contents page, cover, per-section files; validated: manifest/spine/nav/anchors/ids all resolve)
  - `build_worksheets.py` — generates `COMPANION_WORKSHEETS.pdf` (11 printable worksheets, 12 pages)
  - `build_cover_v2.py` — generates `KDP_COVER.jpg` (front cover, 1600×2400, exact 6:9)
  - `build_wrap_cover.py` — generates `KDP_WRAP_COVER.jpg` (paperback wrap: front+spine+back, 300 DPI) + `KDP_WRAP_COVER_SPECS.txt`
  - `build_research.py` — generates `MARKET_RESEARCH_REPORT.pdf` (2 pages) + `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx` (5 sheets)
  - `build/build_cover.py` — superseded cover builder (reference only, not the production path)
- `output/` — the final deliverables:
  1. `FINAL_BOOK.pdf` — interior PDF (71 pages, 6×9 trim, verified TOC)
  2. `FINAL_BOOK.docx` — DOCX interior (Word, static contents page of clickable internal links + unique bookmarks, core properties)
  3. `KINDLE_EBOOK.epub` — Kindle ebook manuscript (EPUB 3: title page, visible contents page, EPUB3 nav TOC — declared with `properties="nav"`, matching OPF/NCX metadata, cover, 19 sections, validated) — **the file type KDP reads for ebooks**; use this for the Kindle upload, with the cover image
  4. `KDP_COVER.jpg` — front cover (1600×2400)
  5. `KDP_WRAP_COVER.jpg` + `KDP_WRAP_COVER_SPECS.txt` — paperback wrap (3803×2775 px, 300 DPI, estimated spine — VERIFY in KDP)
  6. `COMPANION_WORKSHEETS.pdf` — 11 printable worksheets (letter size, 12 pages)
  7. `AMAZON_LISTING.txt` — listing description, positioning, pricing, selling points
  8. `KEYWORDS_AND_CATEGORIES.txt` — 7 backend keyword phrases, categories, BISAC
  9. `MARKET_RESEARCH_REPORT.pdf` — verdict, evidence, competitors, differentiators, sources
  10. `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx` — 5-sheet data workbook
  11. `QUALITY_ASSURANCE_REPORT.txt` — full QA results (see file)
  - plus `CHANGELOG.md` and `assets/` (interior sample pages from the final PDF)

## Rebuild

```bash
cd build
python3 build_book.py        # book DOCX + PDF (run first)
python3 build_epub.py        # Kindle ebook EPUB (validates itself)
python3 build_worksheets.py  # 11-worksheet PDF
python3 build_cover_v2.py    # front cover JPG
python3 build_wrap_cover.py  # paperback wrap JPG + spec (after book)
python3 build_research.py    # research PDF + XLSX
```

Requires: python-docx, reportlab, Pillow, openpyxl, pymupdf (all free; PyPI). No paid tooling; no Amazon services.

## CI

`.github/workflows/mahjong-build.yml` rebuilds and verifies the publication
binaries on pushes to `finalize-mahjong-night-host`, `arena/278f6003-gumroadstore`,
`arena/3dba9c48-gumroadstore`, and `arena/d2fcd89a-gumroadstore` (path-filtered to `build/**`). The verify step
asserts the 71-page interior, 1600×2400 front cover, approved author present in
the interior, no `[Your Name]`/`[Your Imprint]` placeholders, and the EPUB's
14-chapter + Introduction/Conclusion/Appendix/Glossary/References nav coverage, cover,
title/creator metadata, nav declared with `properties="nav"`, and NCX with 19 navPoints. The wrap cover estimate must still be verified in
KDP's live previewer — CI is not a KDP validation tool.
