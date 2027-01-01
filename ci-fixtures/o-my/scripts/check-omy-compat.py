#!/usr/bin/env python3
"""Validate compat/tested-against.json against this tree's c2 manifest."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _parse_semver(s: str) -> tuple[int, int, int]:
    parts = (s or "0.0.0").split(".")
    while len(parts) < 3:
        parts.append("0")
    return tuple(int(p) for p in parts[:3])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--omy-root", type=Path, required=True)
    parser.add_argument("--tested-against", type=Path, required=True)
    args = parser.parse_args()
    manifest_path = args.omy_root / "compat" / "c2.manifest.json"
    if not manifest_path.is_file():
        print(f"missing {manifest_path}", file=sys.stderr)
        sys.exit(2)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    tested = json.loads(args.tested_against.read_text(encoding="utf-8"))
    requires = tested.get("requires", {})
    required_id = requires.get("o_my_contract_id")
    if required_id and manifest.get("contract_id") != required_id:
        print(
            f"INCOMPATIBLE: o-my {manifest.get('contract_id')} != required {required_id}",
            file=sys.stderr,
        )
        sys.exit(1)
    semver = manifest.get("contract_semver", "0.0.0")
    lo = requires.get("o_my_semver_min", "0.0.0")
    hi = requires.get("o_my_semver_max_exclusive", "99.0.0")
    if not (_parse_semver(lo) <= _parse_semver(semver) < _parse_semver(hi)):
        print(f"INCOMPATIBLE: o-my semver {semver} outside [{lo}, {hi})", file=sys.stderr)
        sys.exit(1)
    print(f"o-my core OK: {manifest.get('contract_id')} @ {semver}")


if __name__ == "__main__":
    main()