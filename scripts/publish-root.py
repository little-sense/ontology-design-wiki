#!/usr/bin/env python3
"""Safely copy staged MkDocs output into the GitHub Pages branch root."""

from __future__ import annotations

import shutil
import sys
import hashlib
import json
import subprocess
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path


PROTECTED = {
    ".git",
    ".llm_wiki",
    "docs",
    "data",
    "profiles",
    "references",
    "research",
    "schemas",
    "scripts",
    "tests",
    "wiki",
    "AGENTS.md",
    "mkdocs.yml",
    "requirements-docs.txt",
}
MANIFEST = ".published-files"
PUBLICATION_MANIFEST = "publication-manifest.json"


def staged_files(stage: Path) -> list[str]:
    return sorted(path.relative_to(stage).as_posix() for path in stage.rglob("*") if path.is_file())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def input_digest(root: Path) -> str:
    inputs: list[Path] = [root / "mkdocs.yml", root / "requirements-docs.txt"]
    for directory in ("docs", "data", "research", "schemas", "profiles"):
        inputs.extend(path for path in (root / directory).rglob("*") if path.is_file())
    digest = hashlib.sha256()
    for path in sorted(inputs):
        relative = path.relative_to(root).as_posix()
        digest.update(relative.encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def package_version(name: str) -> str:
    try:
        return version(name)
    except PackageNotFoundError:
        return "unknown"


def publication_record(stage: Path, root: Path, paths: list[str]) -> dict:
    try:
        revision = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            capture_output=True, text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        revision = "unknown"
    files = {relative: sha256(stage / relative) for relative in paths}
    files[".nojekyll"] = hashlib.sha256(b"").hexdigest()
    return {
        "schema_version": "1.0",
        "source_revision": revision,
        "source_input_sha256": input_digest(root),
        "generators": {
            "mkdocs": package_version("mkdocs"),
            "mkdocs-material": package_version("mkdocs-material"),
            "publisher": "scripts/publish-root.py@1"
        },
        "files": dict(sorted(files.items())),
    }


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
    if len(sys.argv) not in (3, 4) or (len(sys.argv) == 4 and sys.argv[3] != "--check"):
        raise SystemExit("usage: publish-root.py STAGED_SITE REPOSITORY_ROOT [--check]")
    stage = Path(sys.argv[1]).resolve()
    root = Path(sys.argv[2]).resolve()
    if not (stage / "index.html").is_file() or not (stage / "search" / "search_index.json").is_file():
        raise SystemExit("Staged site is incomplete; refusing publication.")

    paths = staged_files(stage)
    validate_paths(paths)
    record = publication_record(stage, root, paths)
    if len(sys.argv) == 4:
        stored_path = root / PUBLICATION_MANIFEST
        if not stored_path.is_file():
            raise SystemExit("Publication drift: publication-manifest.json is missing.")
        stored = json.loads(stored_path.read_text(encoding="utf-8"))
        comparable = ("schema_version", "source_input_sha256", "generators", "files")
        if any(stored.get(key) != record.get(key) for key in comparable):
            raise SystemExit("Publication drift: staged output or source inputs differ from the manifest.")
        for relative, digest in record["files"].items():
            target = root / relative
            if not target.is_file() or sha256(target) != digest:
                raise SystemExit(f"Publication drift: {relative} is missing or changed.")
        print(f"Publication is current: {len(record['files'])} generated files match the manifest.")
        return 0

    manifest = root / MANIFEST
    old = set(manifest.read_text(encoding="utf-8").splitlines()) if manifest.exists() else set()
    new = set(paths) | {".nojekyll", PUBLICATION_MANIFEST}
    validate_paths(sorted(new))
    remove_stale(root, old, new)

    for relative in paths:
        source = stage / relative
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    (root / ".nojekyll").write_text("", encoding="utf-8")
    (root / PUBLICATION_MANIFEST).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    manifest.write_text("\n".join(sorted(new)) + "\n", encoding="utf-8")
    print(f"Published {len(new)} generated files to {root} with SHA-256 manifest")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
