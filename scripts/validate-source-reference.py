"""Read-only full-source recovery check; never executes upstream skill code.

The source lock is a procedural reference inventory, not a marketplace package
lock or permission to acquire, load or execute it. Supply the complete separate
enclosure checkout at the immutable revision in upstream.lock.json.
"""
import hashlib
import json
from pathlib import Path
import sys


def verify(source, lock):
    if source.is_symlink() or not source.is_dir():
        raise ValueError("invalid source checkout")
    source = source.resolve()
    expected = {}
    for item in lock["files"]:
        path = source / item["path"]
        if not path.resolve().is_relative_to(source) or path.is_symlink() or not path.is_file():
            raise ValueError("missing or unconfined source")
        if item["path"] in expected:
            raise ValueError("duplicate source record")
        data = path.read_bytes()
        if len(data) != item["size"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError("source identity mismatch")
        expected[item["path"]] = item
    observed = set()
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if relative.parts[0] == ".git":
            continue
        if path.is_symlink():
            raise ValueError("source symlink")
        if path.is_file():
            observed.add(relative.as_posix())
    if observed != set(expected) or lock["path"] not in observed:
        raise ValueError("source recovery set mismatch")
    print(f"Verified {len(expected)} upstream files at {lock['commit']}; no upstream code executed")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("supply the separate complete enclosure source checkout")
    root = Path(__file__).resolve().parents[1]
    lock = json.loads((root / "upstream.lock.json").read_text())["dependencies"][0]
    try:
        verify(Path(sys.argv[1]), lock)
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
