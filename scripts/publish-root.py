#!/usr/bin/env python3
"""Safely copy staged MkDocs output into the GitHub Pages branch root."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path


PROTECTED = {
    ".git",
    ".llm_wiki",
    "docs",
    "references",
    "scripts",
    "wiki",
    "AGENTS.md",
    "mkdocs.yml",
    "requirements-docs.txt",
}
MANIFEST = ".published-files"


def staged_files(stage: Path) -> list[str]:
    return sorted(path.relative_to(stage).as_posix() for path in stage.rglob("*") if path.is_file())


def validate_paths(paths: list[str]) -> None:
    collisions = sorted({path.split("/", 1)[0] for path in paths} & PROTECTED)
    if collisions:
        raise SystemExit(f"Refusing generated paths that collide with source paths: {', '.join(collisions)}")


def remove_stale(root: Path, old: set[str], new: set[str]) -> None:
    for relative in sorted(old - new, reverse=True):
        target = root / relative
        if target.is_file() or target.is_symlink():
            target.unlink()
    parents = sorted({(root / path).parent for path in old - new}, key=lambda p: len(p.parts), reverse=True)
    for parent in parents:
        if parent != root:
            try:
                parent.rmdir()
            except OSError:
                pass


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: publish-root.py STAGED_SITE REPOSITORY_ROOT")
    stage = Path(sys.argv[1]).resolve()
    root = Path(sys.argv[2]).resolve()
    if not (stage / "index.html").is_file() or not (stage / "search" / "search_index.json").is_file():
        raise SystemExit("Staged site is incomplete; refusing publication.")

    paths = staged_files(stage)
    validate_paths(paths)
    manifest = root / MANIFEST
    old = set(manifest.read_text(encoding="utf-8").splitlines()) if manifest.exists() else set()
    new = set(paths) | {".nojekyll"}
    validate_paths(sorted(new))
    remove_stale(root, old, new)

    for relative in paths:
        source = stage / relative
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    (root / ".nojekyll").write_text("", encoding="utf-8")
    manifest.write_text("\n".join(sorted(new)) + "\n", encoding="utf-8")
    print(f"Published {len(new)} generated files to {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

