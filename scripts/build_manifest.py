"""Prepare pending inventory, then build/validate splits from approved decisions."""

import argparse
import json
from pathlib import Path

from vehicle_classifier.data.manifest import build_manifest, prepare_inventory, validate_manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare = commands.add_parser("prepare", help="Metadata only; all rows remain pending")
    prepare.add_argument("--root", type=Path, required=True)
    prepare.add_argument("--out", type=Path, required=True)
    build = commands.add_parser("build", help="Require approved inventory and preserve whole groups")
    build.add_argument("--root", type=Path, required=True)
    build.add_argument("--inventory", type=Path, required=True)
    build.add_argument("--out", type=Path, required=True)
    build.add_argument("--ratios", type=float, nargs=3, default=(0.70, 0.15, 0.15))
    build.add_argument("--seed", type=int, default=2026)
    validate = commands.add_parser("validate", help="Check locked manifest, source hashes and leakage")
    validate.add_argument("--root", type=Path, required=True)
    validate.add_argument("--directory", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            result = {"pending_candidates": prepare_inventory(args.root, args.out), "output": str(args.out)}
        elif args.command == "build":
            result = build_manifest(args.root, args.inventory, args.out, tuple(args.ratios), args.seed)
        else:
            result = validate_manifest(args.root, args.directory)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
