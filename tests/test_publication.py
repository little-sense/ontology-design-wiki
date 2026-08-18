from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

PUBLISHER = Path(__file__).resolve().parents[1] / "scripts" / "publish-docs.py"


class PublicationTests(unittest.TestCase):
    def fixture(self) -> tuple[tempfile.TemporaryDirectory, Path, Path]:
        temporary = tempfile.TemporaryDirectory()
        base = Path(temporary.name)
        root = base / "repo"
        stage = base / "stage"
        (stage / "search").mkdir(parents=True)
        (stage / "index.html").write_text("home", encoding="utf-8")
        (stage / "search" / "search_index.json").write_text("{}", encoding="utf-8")
        root.mkdir()
        (root / "mkdocs.yml").write_text("site_name: test\n", encoding="utf-8")
        (root / "requirements-docs.txt").write_text("mkdocs\n", encoding="utf-8")
        return temporary, root, stage

    def run_publisher(self, stage: Path, root: Path, *arguments: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["python3", str(PUBLISHER), str(stage), str(root), *arguments],
            capture_output=True, text=True,
        )

    def test_publish_manifest_and_drift_check(self) -> None:
        temporary, root, stage = self.fixture()
        self.addCleanup(temporary.cleanup)
        self.assertEqual(self.run_publisher(stage, root).returncode, 0)
        manifest = json.loads((root / "publication-manifest.json").read_text(encoding="utf-8"))
        self.assertIn("index.html", manifest["files"])
        self.assertEqual(self.run_publisher(stage, root, "--check").returncode, 0)
        (root / "docs" / "index.html").write_text("tampered", encoding="utf-8")
        result = self.run_publisher(stage, root, "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Publication drift", result.stderr)

    def test_stale_output_is_removed(self) -> None:
        temporary, root, stage = self.fixture()
        self.addCleanup(temporary.cleanup)
        (stage / "old.html").write_text("old", encoding="utf-8")
        self.assertEqual(self.run_publisher(stage, root).returncode, 0)
        (stage / "old.html").unlink()
        self.assertEqual(self.run_publisher(stage, root).returncode, 0)
        self.assertFalse((root / "docs" / "old.html").exists())

    def test_source_path_collision_fails_closed(self) -> None:
        temporary, root, stage = self.fixture()
        self.addCleanup(temporary.cleanup)
        (stage / ".git").mkdir()
        (stage / ".git" / "unsafe.html").write_text("unsafe", encoding="utf-8")
        result = self.run_publisher(stage, root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("collide", result.stderr)


if __name__ == "__main__":
    unittest.main()
