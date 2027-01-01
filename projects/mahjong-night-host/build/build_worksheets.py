#!/usr/bin/env python3
"""Extract the 11 companion worksheets from the freshly built book interior.

The manuscript appendix is the single source of truth, so the standalone
printable PDF always matches the worksheets included in the paperback/ebook.
"""
import os
import fitz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "output")
BOOK_PDF = os.path.join(OUT, "FINAL_BOOK.pdf")
WORKSHEETS_PDF = os.path.join(OUT, "COMPANION_WORKSHEETS.pdf")

def main():
    if not os.path.exists(BOOK_PDF):
        raise FileNotFoundError(f"Build the book interior first: {BOOK_PDF}")

    source = fitz.open(BOOK_PDF)
    start_page = None
    end_page = len(source)

    for page_no, page in enumerate(source):
        page_text = page.get_text("text")
        if start_page is None and "11 Helpful Companion Worksheets" in page_text:
            start_page = page_no
            continue
        if start_page is not None and page_no > start_page and "Glossary" in page_text:
            end_page = page_no
            break

    if start_page is None:
        raise RuntimeError("Could not locate the Appendix in FINAL_BOOK.pdf.")
    if end_page <= start_page:
        raise RuntimeError("Appendix page range is empty; check the manuscript headings.")

    result = fitz.open()
    result.insert_pdf(source, from_page=start_page, to_page=end_page - 1)
    result.set_metadata({
        "title": "The Mahjong Night Host — 11 Companion Worksheets",
        "author": "Saqib Hayat",
        "subject": "Printable American mahjong night hosting worksheets",
        "keywords": "mahjong, hosting, worksheets, planning, American mahjong",
    })
    result.save(WORKSHEETS_PDF, garbage=4, deflate=True)
    print(f"Companion worksheets written: {WORKSHEETS_PDF} | pages: {len(result)}")
    result.close()
    source.close()

if __name__ == "__main__":
    main()
