# Change Log — Finalization Pass (December 2026)

PR #6's source-correction work plus the production rebuild, on this branch.
Nothing is published or uploaded; the book remains a KDP draft.

## Source corrections (from the finalization branch)

- **Approved author/publisher metadata**: Saqib Hayat / "Independently published" / 2026. Cover, book front matter, PDF metadata, DOCX core properties, worksheets, research report, and workbook all read from one shared `META`.
- **Annual NMJL card references removed from dated-claims**: the book now directs readers to the League's current official card rather than quoting edition-year, release date, hand-count, or fixed prices. Readers are told the card changes every year.
- **Market evidence qualified**: the research verdict now says book-level demand is **not validated** (no keyword volume, sales, or conversion data available); general event/club growth is reported as context, not proof. Directory counts are distinguished from censuses (1,026-club census vs a 1,336-listing directory snapshot).
- **Competitor facts corrected**: The Mahjong Club = 108 pp (was 106); Shen's Mahjong for Beginners cited by surname only (unverified first name removed); annual-card references and price citations removed.
- **Removed unsupported claims**: "51 states/territories" directory wording; exclusivity claims about competitor worksheet bundles (now qualified).
- **Cover builder reads the subtitle from shared metadata** (was hard-coded).

## Production rebuild (this pass)

- `FINAL_BOOK.pdf` rebuilt — 71 pages, 6×9 trim (432×648 pt), Times/Helvetica, per-page header/footer, chapters on new pages, verified TOC page numbers (Introduction 5, Ch1 8, Ch2 11, Ch3 16, Ch4 20, Ch5 24, Ch6 28, Ch7 32, Ch8 37, Ch9 42, Ch10 47, Ch11 50, Ch12 54, Ch13 58, Ch14 62, Conclusion 65, Glossary 67, References 69).
- `FINAL_BOOK.docx` rebuilt — 799 paragraphs, 11 tables; 18 H1s / 141 H2s; static clickable Contents page (18 anchor links, unique bookmarks); core properties set.
- `KDP_COVER.jpg` rebuilt — 1600×2400 (exact 6:9); front cover shows "BY SAQIB HAYAT".
- **`KDP_WRAP_COVER.jpg` generated** (new) — front+spine+back, 3803×2775 px (12.6775"×9.25"), 300 DPI, RGB; spine size estimated (71 pages × 0.0025") and marked as an estimate — VERIFY in KDP's live previewer before submission. Spine reads "THE MAHJONG NIGHT HOST · SAQIB HAYAT" bottom-to-top; back panel carries title, factual blurb, author, marked barcode placeholder.
- `KDP_WRAP_COVER_SPECS.txt` — machine-readable spec sheet.
- `COMPANION_WORKSHEETS.pdf` rebuilt — 11 worksheets, 12 pages, letter, author Saqib Hayat in metadata.
- `MARKET_RESEARCH_REPORT.pdf` rebuilt — 2 pages (tightened from 3); competitor table on page 1 with differentiators/sources/uncertainties on page 2; workbook properties set (title, creator).
- `SOURCES_AND_COMPETITOR_ANALYSIS.xlsx` rebuilt — 5 sheets; 9 competitors; sources with URLs.
- `assets/` re-rendered from the final PDF (sample chapter, checklist, schedule, chapter 8 opening).

## Internal fixes

- Worksheets metadata: author = Saqib Hayat (was placeholder text).
- Wrap-cover spec file formatting bug fixed (implicit string concatenation repeated the title line 60×).
- `build_wrap_cover.py` spine text removed from front panel (was misplaced).
- Research-report spacing tightened (avoids a widow page; competitor table fits page 1).
- CI workflow now triggers on `arena/278f6003-gumroadstore` pushes in addition to `finalize-mahjong-night-host`.

## Not changed / not claimed

- No Amazon upload, no KDP publication, no release — book remains a draft.
- No Gumroad products changed.
- No merge to main.
- Worksheets are letter-size printable PDFs; confirm print scale/margins in Acrobat before placement.

## Kindle ebook TOC fix — rebuild (this branch)

- `build/build_book.py` — **replaced the live Word TOC field** (`updateFields` + `TOC \o "1" \h \z`) with a **static, visible Contents page** of 18 clickable internal links: Introduction, all 14 chapters, Conclusion, Glossary, References and Further Resources. Removed the "Right-click and choose 'Update Field'" placeholder run entirely. Added unique bookmarks `_toc_01`–`_toc_18` (unique ids + names, schema-ordered) at each H1; links and bookmarks now resolve 1:1. No fields, no update-on-open prompts.
- `build/build_epub.py` — **new**. Builds `output/KINDLE_EBOOK.epub`: EPUB 3 manuscript (title page, visible contents page, EPUB 3 `<nav epub:type="toc">` with 18 clickable entries, NCX TOC mirror, per-section XHTML files for Intro/Ch1–14/Conclusion/Glossary/References with unique ids, serif CSS, front cover, `cover-image` manifest property). Self-validates before writing: mimetype/container, OPF manifest↔spine↔nav alignment, all nav/contents targets resolve to existing ids, unique ids, no duplicate H1s, no placeholder text, author/publisher present, no invented ISBN.
- `output/FINAL_BOOK.docx` rebuilt — visible static Contents page (18 clickable links), 18 bookmarks, 18 H1s, 141 H2s, 11 tables, no field codes, core properties set.
- `output/KINDLE_EBOOK.epub` — **new deliverable** for the Kindle ebook manuscript. Kindle uploads read EPUB; this is the intended file type for the KDP ebook upload. No EPUB renderer is available offline; the file has been structurally validated (see below) but has **not** been opened in Kindle Previewer / KDP's live previewer.
- Validation run locally:
  - DOCX: 18 internal links ↔ 18 bookmarks (unique ids + names), all resolve, no placeholder text, no `updateFields` in settings, no `TOC` field, 18 H1s / 141 H2s / 11 tables.
  - EPUB: mimetype stored first; `META-INF/container.xml` rootfile = `OEBPS/content.opf`; OPF parses (dc:title, dc:creator = Saqib Hayat, cover); spine = title+contents+18 sections; nav.xhtml has 18 `<a>` entries to all 18 sections + no duplicates; 18 h1 ids unique across all files; no placeholder text; no invented ISBN; author name in OPF.
  - PDF: unchanged (71 pages, 432×648 pt, TOC page numbers verified).
- `.github/workflows/mahjong-build.yml` — triggers on this branch; EPUB build step + EPUB verify assertions (mimetype, OPF title/creator, nav coverage, cover property) added; EPUB added to the uploaded artifact bundle.
- `README.md` updated for the new deliverable.

## Not changed / not claimed (this fix)

- Paperback interior/cover unchanged (pages/trim identical).
- No Amazon upload or publish — book remains a draft.
- No KDP Previewer / Kindle Previewer validation performed (not available offline) — the EPUB is validated at the structural/package level only.

## Kindle navigation fix — KDP warning resolution (this branch)

- `build/build_epub.py` (source fix):
  - Manifest now declares nav.xhtml with `properties="nav"` — the EPUB 3 marker that tells Kindle/KDP which file is the navigation document. This was the missing ingredient behind the "Missing Table of Contents" warning.
  - NCX mirror is now strict: `dtb:uid` matches the OPF identifier; `playOrder` present on every navPoint; `<content src>` is a plain file path (the file itself opens on the chapter `<h1>`; fragments are unnecessary and were removed from the NCX path).
  - Validator extended to check these properties directly (nav manifest item `properties="nav"`, NCX `navMap`/`<content src>` resolution, OPF/NCX identifier symmetry, nav `epub:type="toc"` + fragment resolution).
- `output/KINDLE_EBOOK.epub` rebuilt and self-validated; all 18 nav links and 18 NCX navPoints resolve to the chapter ids.
- CI verify step extended with the same gates (nav `properties="nav"`, NCX ≥18 navPoints with playOrder and content src, `epub:type="toc"` declared); workflow now also triggers on `arena/d2fcd89a-gumroadstore`.
- Not run: official EPUBCheck (no Java runtime in this sandbox) and Kindle Previewer / KDP live previewer (owner-side).
