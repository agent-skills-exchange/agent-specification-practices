"""Synthetic recovery-check regressions; no upstream code execution or network."""
import contextlib
import hashlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "scripts/validate-source-reference.py"
SPEC = importlib.util.spec_from_file_location("source_reference", MODULE)
RECOVERY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RECOVERY)


class SourceReferenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.source = Path(self.tmp.name) / "source"
        self.source.mkdir()
        data = b"synthetic instruction fixture\n"
        (self.source / "SKILL.md").write_bytes(data)
        self.lock = {"commit": "1" * 40, "path": "SKILL.md", "files": [
            {"path": "SKILL.md", "size": len(data), "sha256": hashlib.sha256(data).hexdigest()},
        ]}

    def check(self):
        with contextlib.redirect_stdout(io.StringIO()):
            RECOVERY.verify(self.source, self.lock)

    def test_exact_source(self):
        self.check()

    def test_changed_source(self):
        (self.source / "SKILL.md").write_text("changed")
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_source(self):
        (self.source / "SKILL.md").unlink()
        with self.assertRaises(ValueError):
            self.check()

    def test_extra_source(self):
        (self.source / "extra.txt").write_text("extra")
        with self.assertRaises(ValueError):
            self.check()

    def test_escaped_source(self):
        self.lock["files"][0]["path"] = "../outside"
        with self.assertRaises(ValueError):
            self.check()

    def test_symlink_source(self):
        (self.source / "SKILL.md").unlink()
        (self.source / "SKILL.md").symlink_to(Path(self.tmp.name) / "outside")
        with self.assertRaises(ValueError):
            self.check()

    def test_duplicate_record(self):
        self.lock["files"].append(self.lock["files"][0].copy())
        with self.assertRaises(ValueError):
            self.check()

    def test_git_metadata_is_not_source(self):
        metadata = self.source / ".git"
        metadata.mkdir()
        (metadata / "config").write_text("synthetic metadata, not consulted")
        self.check()


if __name__ == "__main__":
    unittest.main()
