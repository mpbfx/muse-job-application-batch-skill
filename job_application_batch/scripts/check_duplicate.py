#!/usr/bin/env python3
"""Check whether the same company + role already has an application record.

Usage:
  check_duplicate.py --company 公司名 --role 岗位名 [--dir ~/workspace/applications]
Exit code 0 = no duplicate found, 2 = duplicate found.
"""
import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--company", required=True)
    parser.add_argument("--role", required=True)
    parser.add_argument("--dir", default=str(Path.home() / "workspace" / "applications"))
    args = parser.parse_args()

    app_dir = Path(args.dir).expanduser()
    if not app_dir.exists():
        print("no applications directory yet, no duplicate")
        return 0

    hits = []
    for path in sorted(app_dir.glob("*.md")):
        name = path.name
        if args.company in name and args.role in name:
            hits.append(str(path))
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if args.company in text and args.role in text:
            hits.append(str(path))

    if hits:
        print("DUPLICATE FOUND, do not apply again:")
        for hit in hits:
            print(f"  {hit}")
        return 2
    print(f"no record for {args.company} / {args.role}, safe to apply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
