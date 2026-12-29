# gumroadstore

Digital product storefront workspace. This repository contains two independent
product projects, each in its own subfolder under `projects/`.

## Projects

### 1. Wedding Photographer's Difficult Conversations Kit
`projects/wedding-photographers-kit/`

A DigiNest digital product: scripts, templates, and guides that help wedding
photographers handle difficult client conversations.

- `content/` — master content, quality review, quick-start guide
- `design/` — brand guidelines, cover and preview assets
- `marketing/` — FAQ, product description, metadata, promotional copy
- `product/` — finished kit (DOCX/PDF)
- `quality-checks/` — content audit, document validation, final checklist
- `research/` — competitor analysis, product positioning
- `source/document-generation-code/` — document generation scripts

### 2. The Mahjong Night Host
`projects/mahjong-night-host/`

An Amazon KDP ebook + companion assets: a practical guide to planning, setting
up, and hosting a beginner-friendly American mahjong night.

- `build/` — manuscript source and Python build scripts (book, worksheets,
  cover, research report)
- `output/` — the 9 final deliverables (DOCX, PDF, cover JPG, worksheets PDF,
  Amazon listing, keywords/categories, research report, competitor XLSX, QA
  report) plus interior sample pages in `output/assets/`

## Notes

- Each project is self-contained; nothing is shared between them.
- Built entirely with free tools (Python, python-docx, reportlab, Pillow,
  openpyxl). No paid software or services.
