#!/usr/bin/env python3
"""Validate editorial Markdown and generated local site links."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


WIKI_LINK = re.compile(r"\[\[[^\]]+\]\]")
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        href = dict(attrs).get("href")
        if href:
            self.links.append(href)


def check_markdown(root: Path) -> list[str]:
    errors: list[str] = []
    for page in sorted((root / "source").rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(root)
        if not text.startswith("---\n") or "\ntitle:" not in text.split("---", 2)[1]:
            errors.append(f"{rel}: missing YAML title")
        if len(re.findall(r"^# ", text, flags=re.MULTILINE)) != 1:
            errors.append(f"{rel}: expected exactly one H1")
        if WIKI_LINK.search(text):
            errors.append(f"{rel}: unresolved Obsidian wiki link")
        for target in MARKDOWN_LINK.findall(text):
            if not target.strip():
                errors.append(f"{rel}: empty Markdown link")
    return errors


def check_html(stage: Path) -> list[str]:
    errors: list[str] = []
    for page in sorted(stage.rglob("*.html")):
        parser = LinkParser()
        parser.feed(page.read_text(encoding="utf-8"))
        for href in parser.links:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or href.startswith(("mailto:", "#")):
                continue
            path = unquote(parsed.path)
            if not path:
                continue
            if path.startswith("/ontology-design-wiki/"):
                path = path.removeprefix("/ontology-design-wiki/")
                target = stage / path
            elif path.startswith("/"):
                continue
            else:
                target = (page.parent / path).resolve()
            if str(target).endswith("/") or target.is_dir():
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{page.relative_to(stage)}: missing local target {href}")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: check-site.py STAGED_SITE")
    root = Path(__file__).resolve().parent.parent
    stage = Path(sys.argv[1]).resolve()
    errors = check_markdown(root) + check_html(stage)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Editorial and generated-link checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
