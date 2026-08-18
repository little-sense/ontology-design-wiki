#!/usr/bin/env python3
"""Recover page-delimited text from a damaged PDF using MuPDF's repair mode."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("text_output", type=Path)
    parser.add_argument("report_output", type=Path)
    args = parser.parse_args()

    try:
        import pymupdf
    except ImportError as error:
        raise SystemExit("PyMuPDF is required; see source/installed-software.md") from error

    source = args.pdf.resolve()
    document = pymupdf.open(source)
    pages: list[str] = []
    page_reports: list[dict] = []
    for index in range(document.page_count):
        error_message = None
        try:
            text = document[index].get_text("text")
        except Exception as error:  # MuPDF can recover later pages after one bad object.
            text = ""
            error_message = f"{type(error).__name__}: {error}"
        pages.append(f"\n\n===== PDF PAGE {index + 1} =====\n\n{text.rstrip()}\n")
        page_reports.append({
            "page": index + 1,
            "characters": len(text),
            "words": len(text.split()),
            "error": error_message,
        })

    args.text_output.parent.mkdir(parents=True, exist_ok=True)
    args.report_output.parent.mkdir(parents=True, exist_ok=True)
    args.text_output.write_text("".join(pages), encoding="utf-8")
    report = {
        "source": source.as_posix(),
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "page_count": document.page_count,
        "document_repaired": bool(document.is_repaired),
        "pages_with_text": sum(page["characters"] > 0 for page in page_reports),
        "pages_over_100_words": sum(page["words"] >= 100 for page in page_reports),
        "total_words": sum(page["words"] for page in page_reports),
        "page_reports": page_reports,
        "mupdf_warnings": pymupdf.TOOLS.mupdf_warnings().splitlines(),
    }
    args.report_output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(
        f"Recovered {report['total_words']} words from "
        f"{report['pages_with_text']}/{report['page_count']} pages; "
        f"{report['pages_over_100_words']} pages have at least 100 words."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
