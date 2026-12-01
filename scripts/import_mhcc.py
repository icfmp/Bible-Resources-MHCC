#!/usr/bin/env python3
"""Import the exact selected MHCC files from pinned public Git trees, without rewriting content."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(sys.argv[1]).resolve()
PINS = {
    "released": "3740be892e52bd285768d3f7ea9c885701e6853e",
    "historical_modern": "860553c0ad72b19017cc9791c7a833d56558e7f1",
    "chapter_cache": "2558295b5c0a166ee7c6352dcb9ba03121e04fac",
    "french_branch": "83438b1aa6e2b857bd739384678b3138032177ed",
}
def git(*args):
    return subprocess.check_output(["git", "-C", str(UPSTREAM), *args])
def tree(ref):
    for line in git("ls-tree", "-r", "-z", ref).split(b"\0"):
        if not line:
            continue
        meta, name = line.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        if kind == "blob":
            yield mode, oid, name.decode()
def edition_path(path):
    return path.startswith(("sources/", "modules/", "config/")) and any(
        name in path.lower() for name in ("mhcc", "hmcc", "ccmh"))
records = []
def copy(ref, mode, oid, src, dst):
    data = git("cat-file", "blob", oid)
    assert hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == oid
    path = ROOT / dst
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise ValueError(f"Refusing to overwrite {dst}")
    path.write_bytes(data)
    if mode == "100755":
        path.chmod(0o755)
    records.append(dict(commit=ref, source=src, destination=dst, git_blob=oid,
                        sha256=hashlib.sha256(data).hexdigest(), bytes=len(data)))
for name, ref in PINS.items():
    for mode, oid, src in tree(ref):
        dst = None
        if name == "released":
            if edition_path(src) or src == "COPYING":
                dst = src
            elif src.startswith(("docs/", "scripts/", "tests/")) and any(
                n in src.lower() for n in ("commentary", "mhcc", "hmcc", "ccmh")):
                dst = "archive/shared-toolchain/" + src
        elif name == "historical_modern":
            if src.startswith("work/mhcc-modern/") or (src.startswith(("scripts/", "tests/", "docs/")) and any(n in src.lower() for n in ("mhcc", "hmcc", "commentary_modern"))):
                dst = "archive/historical-modern/" + src
        elif name == "chapter_cache" and "/hmcc-french/editorial/packets/" in src:
            dst = "archive/chapter-cache/" + src
        elif name == "french_branch" and edition_path(src) and "/hmcc-french/" in src:
            # Keep branch-specific files not already identical in the released tree.
            current = ROOT / src
            if not current.exists() or hashlib.sha1(b"blob " + str(current.stat().st_size).encode() + b"\0" + current.read_bytes()).hexdigest() != oid:
                dst = "archive/french-branch/" + src
        if dst:
            copy(ref, mode, oid, src, dst)
accepted = ROOT / "archive/historical-modern/work/mhcc-modern/production/accepted"
manuscripts = ROOT / "sources/cleaned/commentaries/fr/hmcc-french/editorial/manuscripts"
assert len(list(accepted.glob("*.md"))) == 1189
assert len(list(manuscripts.glob("*.xml"))) == 1189
for r in records:
    assert hashlib.sha256((ROOT / r["destination"]).read_bytes()).hexdigest() == r["sha256"]
receipt = {"schema": 1, "upstream": "https://github.com/icfmp/Bible-Resources",
           "pins": PINS, "files": records, "historical_modern_chapters": 1189,
           "french_manuscripts": 1189, "publication": False}
out = ROOT / "migration"
out.mkdir(exist_ok=True)
(out / "IMPORT_RECEIPT.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"imported_files": len(records), "bytes": sum(r["bytes"] for r in records),
                  "historical_modern_chapters": 1189, "french_manuscripts": 1189}))
