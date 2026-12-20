#!/usr/bin/env python3
"""Serve Mermaid from this site instead of a CDN.

    python tools/vendor_mermaid.py           download the pinned tarball, verify it, extract, record sha256
    python tools/vendor_mermaid.py --check   no network: fail if a vendored file's sha256 differs

To move to a new Mermaid release, change version, tarball and integrity in tools/vendor.json
(from https://registry.npmjs.org/mermaid/<version>), then run without --check.
Standard library only.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import sys
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / "tools" / "vendor.json"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check(spec: dict) -> list[str]:
    errors = []
    for name, f in spec["files"].items():
        path = ROOT / f["to"]
        if not path.is_file():
            errors.append(f"missing {f['to']}")
        elif sha256(path.read_bytes()) != f["sha256"]:
            errors.append(f"{f['to']} does not match the sha256 recorded for {name}")
    return errors


def fetch(spec: dict) -> None:
    algo, _, want = spec["integrity"].partition("-")
    if algo != "sha512":
        raise SystemExit(f"unsupported integrity algorithm {algo}")
    with urllib.request.urlopen(spec["tarball"], timeout=60) as r:  # noqa: S310 (https URL from the lock file)
        blob = r.read()
    got = base64.b64encode(hashlib.sha512(blob).digest()).decode()
    if got != want:
        raise SystemExit("tarball does not match the registry's sha512 integrity; nothing written")
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
        for name, f in spec["files"].items():
            member = tar.getmember(name)
            if not member.isfile():
                raise SystemExit(f"{name} is not a regular file in the tarball")
            extracted = tar.extractfile(member)
            assert extracted is not None
            data = extracted.read()
            out = ROOT / f["to"]
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
            f["sha256"] = sha256(data)
            print(f"wrote {f['to']} ({len(data)} bytes)")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    spec = lock["mermaid"]
    if args.check:
        errors = check(spec)
        for e in errors:
            print(e, file=sys.stderr)
        if not errors:
            print(f"mermaid {spec['version']}: vendored files match")
        return 1 if errors else 0
    fetch(spec)
    LOCK.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
