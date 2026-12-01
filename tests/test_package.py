"""Synthetic package/contract checks, not provider or hardware qualification."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"specification-document", "hardware-specification-review"}
PIN = "dd64eddccadfa734ac820bf8c7d677860a79bbf7"
REPOSITORY = "https://github.com/agent-skills-exchange/agent-enclosure-workflow"
UPSTREAM_PATH = "skills/dfm-assembly/SKILL.md"
PRIVATE = re.compile(r"/home/|/data_drive/|file://|192\.168\.|"
                     r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|"
                     r"\.cursor-secrets|\.skillspector-baseline", re.I)


def load(path):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError("duplicate JSON key")
            value[key] = item
        return value
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def local(root, source, value):
    if not value or Path(value).is_absolute():
        raise ValueError("absolute or empty reference")
    target = (source.parent / value).resolve()
    if not target.is_relative_to(root.resolve()) or not target.is_file():
        raise ValueError("missing or unconfined reference")
    return target


def validate(root):
    if root.is_symlink():
        raise ValueError("package symlink")
    root = root.resolve()
    expected_external = f"{REPOSITORY}/blob/{PIN}/{UPSTREAM_PATH}"
    for path in root.rglob("*"):
        if ".git" in path.relative_to(root).parts:
            continue
        if path.is_symlink():
            raise ValueError("source symlink")
        if path.name.startswith(".skillspector-baseline") or path.name == "hansei.md":
            raise ValueError("private baseline/history")
        if path.is_file() and path.suffix in {".md", ".json", ".yml"}:
            text = path.read_text(encoding="utf-8")
            if PRIVATE.search(text):
                raise ValueError("private source marker")
            if path.suffix == ".md":
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if "://" in target:
                        if target != expected_external:
                            raise ValueError("undeclared/unpinned external reference")
                    else:
                        local(root, path, target.split("#", 1)[0])
    index = load(root / "dependencies.json")
    if set(index["skills"]) != NAMES:
        raise ValueError("wrong collection owners")
    entries = list(root.rglob("SKILL.md"))
    if len(entries) != 2 or {p.parent.name for p in entries} != NAMES:
        raise ValueError("missing or duplicate owner")
    for name in NAMES:
        entry = root / "skills" / name / "SKILL.md"
        text = entry.read_text()
        header = text.split("---", 2)
        if len(header) != 3 or header[0] != "":
            raise ValueError("missing frontmatter")
        if f"\nname: {name}\n" not in header[1] or "disable-model-invocation: true" not in header[1]:
            raise ValueError("frontmatter owner/activation mismatch")
        if "agent-skills-exchange-dependencies: dependencies.json" not in header[1]:
            raise ValueError("missing declaration")
        path = local(root, root / "dependencies.json", index["skills"][name]["manifest"])
        if path != entry.parent / "dependencies.json":
            raise ValueError("wrong manifest owner")
        manifest = load(path)
        if manifest["schema_version"] != 1 or manifest["features"] != ["guidance"]:
            raise ValueError("unsupported runtime claim")
        for key in ("hosts", "software", "skills", "network", "credentials", "lockfiles"):
            if manifest[key]:
                raise ValueError("unreviewed execution dependency")
        project_path = entry.parent / "project-contract.json"
        project = load(project_path)
        for target in project["references"] + project["source_locks"]:
            local(root, project_path, target)
        adapter = project["project_adapter_contract"]
        local(root, project_path, adapter["path"])
        if adapter["bundled"] is not False or "blocks" not in adapter["required_for"]:
            raise ValueError("missing fail-closed unbundled-adapter contract")
        expected_names = NAMES - {name}
        if name == "hardware-specification-review":
            expected_names = expected_names | {"dfm-assembly"}
        if {item["name"] for item in project["phase_links"]} != expected_names:
            raise ValueError("missing/changed phase relationship")
        for dependency in project["phase_links"]:
            if dependency["source"] == "same-repository":
                target = local(root, project_path, dependency["path"])
                if dependency["name"] not in NAMES or target.parent.name != dependency["name"]:
                    raise ValueError("wrong sibling owner")
            elif dependency["source"] == "upstream":
                if (dependency["repository"], dependency["commit"], dependency["path"]) != (REPOSITORY, PIN, UPSTREAM_PATH):
                    raise ValueError("upstream pin drift")
                if dependency["optional"] is not True:
                    raise ValueError("unreviewed mandatory dependency")
            else:
                raise ValueError("unknown dependency source")
    lock = load(root / "upstream.lock.json")["dependencies"]
    if len(lock) != 1 or (lock[0]["repository"], lock[0]["commit"], lock[0]["path"]) != (REPOSITORY, PIN, UPSTREAM_PATH):
        raise ValueError("upstream lock mismatch")
    if lock[0]["vendored"] is not False or lock[0]["license"] != "GPL-3.0-only":
        raise ValueError("unreviewed vendoring/licence")
    if lock[0]["recovery"] != "complete-repository-at-commit" or lock[0]["package_install_claim"] is not False:
        raise ValueError("false standalone installation claim")
    files = lock[0]["files"]
    if len({item["path"] for item in files}) != len(files):
        raise ValueError("duplicate recovery source")
    for item in files:
        if not re.fullmatch(r"[a-f0-9]{64}", item["sha256"]) or type(item["size"]) is not int or item["size"] < 0:
            raise ValueError("invalid source identity")
    if not {UPSTREAM_PATH, "LICENSE", "docs/adapter-contract.md", "skills/dfm-assembly/project-contract.json"}.issubset({item["path"] for item in files}):
        raise ValueError("incomplete source recovery contract")
    return len(NAMES)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "package"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.addCleanup(self.tmp.cleanup)

    def change(self, file, before, after):
        path = self.root / file
        text = path.read_text()
        self.assertIn(before, text)
        path.write_text(text.replace(before, after))

    def fails(self):
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_complete_source(self):
        self.assertEqual(validate(self.root), 2)

    def test_missing_reference(self):
        (self.root / "docs/project-interfaces.md").unlink()
        self.fails()

    def test_missing_template(self):
        (self.root / "skills/specification-document/templates/specification.md").unlink()
        self.fails()

    def test_missing_lock(self):
        (self.root / "upstream.lock.json").unlink()
        self.fails()

    def test_path_escape(self):
        self.change("skills/specification-document/SKILL.md", "(reference.md)", "(../../../../outside.md)")
        self.fails()

    def test_absolute_reference(self):
        with self.assertRaises(ValueError):
            local(self.root, self.root / "README.md", "/etc/passwd")

    def test_symlink(self):
        (self.root / "linked").symlink_to(self.root / "README.md")
        self.fails()

    def test_extra_owner(self):
        path = self.root / "extra/SKILL.md"
        path.parent.mkdir()
        path.write_text("unexpected")
        self.fails()

    def test_wrong_name(self):
        self.change("skills/specification-document/SKILL.md", "name: specification-document", "name: wrong")
        self.fails()

    def test_duplicate_json(self):
        (self.root / "dependencies.json").write_text('{"skills":{},"skills":{}}')
        self.fails()

    def test_private_marker(self):
        (self.root / "private.md").write_text("file:///private-example")
        self.fails()

    def test_private_history(self):
        (self.root / "hansei.md").write_text("history")
        self.fails()

    def test_private_baseline(self):
        (self.root / ".skillspector-baseline.yaml").write_text("exceptions: []")
        self.fails()

    def test_floating_upstream(self):
        self.change("skills/hardware-specification-review/SKILL.md", PIN, "main")
        self.fails()

    def test_manifest_upstream_drift(self):
        self.change("skills/hardware-specification-review/project-contract.json", PIN, "0" * 40)
        self.fails()

    def test_lock_drift(self):
        self.change("upstream.lock.json", PIN, "0" * 40)
        self.fails()

    def test_no_false_bundling(self):
        self.change("skills/specification-document/project-contract.json", '"bundled": false', '"bundled": true')
        self.fails()

    def test_missing_phase_relationship(self):
        path = self.root / "skills/hardware-specification-review/project-contract.json"
        project = load(path)
        project["phase_links"].pop()
        path.write_text(json.dumps(project))
        self.fails()

    def test_missing_recovery_dependency(self):
        path = self.root / "upstream.lock.json"
        lock = load(path)
        lock["dependencies"][0]["files"] = [item for item in lock["dependencies"][0]["files"] if item["path"] != "docs/adapter-contract.md"]
        path.write_text(json.dumps(lock))
        self.fails()

    def test_no_added_credentials(self):
        self.change("skills/specification-document/dependencies.json", '"credentials": []', '"credentials": ["implicit"]')
        self.fails()

    def test_publication_closure_invariants(self):
        content = (self.root / "skills/specification-document/SKILL.md").read_text()
        for phrase in ("one permanent mirror ID", "Text", "cover image", "ETag", "actual mirror export", "Never resolve before"):
            self.assertIn(phrase, content)
        detail = (self.root / "skills/specification-document/reference.md").read_text()
        for phrase in ("w:br", "w:cr", "w:tab", "not a guaranteed permanent backup", "not passed"):
            self.assertIn(phrase, detail)

    def test_hardware_evidence_boundaries(self):
        core = (self.root / "skills/hardware-specification-review/SKILL.md").read_text()
        detail = (self.root / "skills/hardware-specification-review/reference.md").read_text()
        for phrase in ("read-only", "not ready to order", "not an independent review", "never clears manufacture"):
            self.assertIn(phrase, core)
        for phrase in ("inventory", "parasitically", "critical-path", "per good unit"):
            self.assertIn(phrase, detail)

    def test_licence_disclosure_and_readonly_ci(self):
        self.assertIn("Version 3, 29 June 2007", (self.root / "LICENSE").read_text())
        self.assertIn("Assisted-by: Briar", (self.root / "README.md").read_text())
        ci = (self.root / ".github/workflows/validate.yml").read_text()
        self.assertIn("contents: read", ci)
        self.assertIn("persist-credentials: false", ci)
        self.assertRegex(ci, r"uses: actions/checkout@[0-9a-f]{40}")
        self.assertNotIn("secrets.", ci)


if __name__ == "__main__":
    unittest.main()
