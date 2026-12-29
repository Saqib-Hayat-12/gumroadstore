# Change Log — Latest Rebuild (December 2026)

This file explains the substantial improvements made to The Mahjong Night Host
in the 2026-12-28 production pass. PR #5 was merged to main. The current owner-approved correction pass is on branch `finalize-mahjong-night-host`; nothing is published.

## Manuscript (build/manuscript.md) — 13,175 words (was ~12,700)

**Structure and accuracy**
- Updated every market figure to freshly verified reported figures, each with
  a named source and date (Eventbrite +179% events / +365% searches 2023→2024;
  Axios ~94% more game nights 2026; Yelp 2026 Trend Forecast: clubs +4,467%,
  lessons +819%, Sep 2024–Aug 2025; 2026 club census ~1,026 Texas-led;
  Al Jazeera Dec 2026 directory count 1,336; 165,000+ AMJA newsletter
  subscribers; WSJ summer camps 2026).
- Corrected the annual-card references to the verified 2026 card: League's
  89th, released spring 2026, valid through March 31, 2027, $14 standard /
  $15 Large Print / $35 Mega (per the League's storefront).
- Fixed the "first ten minutes" coaching-dialogue reference to the current
  card (replaces an outdated hand-name that was not from the card) and
  added a source-attribution note to the 2026 card description (55 hands in
  nine sections per a player guide — flagged as to-confirm).
- Fixed an unverified bookstore-style claim in the references (Get Your Mahj
  On is published by HarperCollins, pre-order April 6, 2027 — corrected from
  an earlier "Harvest" attribution).
- Set the approved author metadata to Saqib Hayat and the publisher field to Independently published.

**New value added**
- Chapter 3: "Protecting your energy as a host" — explicit host-burnout
  guardrails (end-time cushion, decompression ritual, tracking your own load).
- Chapter 4: scenario table (six weeks vs. two-three weeks vs. under 72
  hours) for the timeline; explicit print/collect/archive loop.
- Chapter 5: a "Who to invite, by scenario" table (first night vs. established
  group vs. busy adults).
- Chapter 6: rack/pusher/table-cover/scoring-pad equipment notes, and
  concrete 2026 pricing figures verified from the League storefront.
- Chapter 10: a dedicated pacing-tips sub-section (first-hand slow, breaks
  are refills, wrap-don't-grind, phone glances).
- Chapter 11: seating rules of thumb (beginners next to helpers, expert
  opposition, host sits East for night one, East rotation).
- Chapter 12: three new snags with fixes — food running out, spill on the
  mat/tiles, phone-scrolling room.
- Chapter 13: "The first three months, in a nutshell" (launch / stabilize /
  structure).
- Glossary: extended (East, flowers and seasons, table definition).
- References: now carries dated source links, not bare attributions.

## Production files

**DOCX (FINAL_BOOK.docx)**
- Chapter breaks added — every chapter starts on a new page.
- Built-in heading styles (Heading 1/2/3) with outline levels — chapters
  populate Word's navigation pane.
- Live Word TOC field ("TOC \\o \"1-2\" \\h \\z") + w:updateFields so Word
  refreshes the TOC on open.
- Running header (book title, uppercase) + footer (live page-number field).
- Core properties set (title, subject, author, language, category, comments).
- Front matter: title page with placeholder author, copyright page (updated to
  placeholders + version), and Contents page.
- Table styling: green header row, alternating row shading, 8.5pt body text.

**PDF (FINAL_BOOK.pdf)** — 73 pages, 6x9 (432x648pt)
- Chapter breaks added; per-page header/footer; keep-with-next on headings;
  table/cell styling; ASCII text renders without clipping.
- Chapter-only Contents with accurate page numbers (verified by locating
  each chapter's actual first page — matches the TOC).
- PDF document metadata set (title, subject, author, creator, keywords).
- 4-item sample set regenerated from real PDF renders.

**Cover (KDP_COVER.jpg)**
- 1600x2400 (exact 6:9), RGB, JPEG q95.
- Cover builder now reads the approved author name from shared metadata; generated cover still needs rebuilding.
- Fixed stale output paths in build_cover_v2.py / build_cover.py.

**Worksheets (COMPANION_WORKSHEETS.pdf)** — 11 worksheets, letter, 12 pages
- Fixed broken page-template selection (all pages previously rendered the
  title-page decoration); title page now renders only on page 1.
- Fixed trailing blank page (PageBreak now applied between, not after
  worksheets).
- ASCII checkboxes (the previous glyph rendered as a black square).
- Real table-setup diagram on Worksheet 4 (top-view 3x3 layout).
- New Worksheet 11: Troubleshooting Reference (12 snags + fixes).
- Updated title-page copy and worksheet list to match.

**Research (MARKET_RESEARCH_REPORT.pdf / SOURCES_AND_COMPETITOR_ANALYSIS.xlsx)**
- Sources refreshed: fresh verified figures with dates and URLs.
- 9 competitors (was 6) — added Elaine Sandberg & Tom Sloper, Ruoyi Jiang
  (Mahjong For Dummies), Alyssa Gross (Play Mahjong!), Gregg Swain (American
  Mah Jongg for Everyone).
- Source links (URLs) now included in the PDF report and XLSX.
- Differentiator #2 updated for 11 worksheets (was 10).

**Cover builders**
- Superseded build_cover.py docstring now marked so the canonical cover is
  build_cover_v2.py.

## Validation

- All files rebuilt clean from source on 2026-12-29 (see quality report).
- DOCX TOC field + header/footer + heading outlines verified via XML
  inspection (LibreOffice unavailable in this environment — see limitations).
- PDF verified visually (rendered pages) and by text extraction.
- Interior sample pages are REAL renders of the final PDF, not mock-ups.

## Explicitly not changed

- No Amazon publish/upload — book is NOT published.
- No Gumroad products changed.
- This correction branch is separate from main; changes require review before merge.
- Author name approved: Saqib Hayat. Publisher field: Independently published.
