#!/usr/bin/env python3
"""Create one application record file per company + role. Refuses duplicates.

Usage:
  new_record.py --company 公司名 --role 岗位名 --status 已投递 \
      [--platform 平台] [--location 城市] [--deadline 2026-12-31] \
      [--credential 候选人编号] [--note 备注]
"""
import argparse
import re
import sys
from datetime import date, datetime
from pathlib import Path


def safe(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|\s]+', "-", name).strip("-")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--company", required=True)
    parser.add_argument("--role", required=True)
    parser.add_argument("--status", default="已投递")
    parser.add_argument("--platform", default="")
    parser.add_argument("--location", default="")
    parser.add_argument("--deadline", default="")
    parser.add_argument("--credential", default="")
    parser.add_argument("--note", default="")
    parser.add_argument("--dir", default=str(Path.home() / "workspace" / "applications"))
    args = parser.parse_args()

    app_dir = Path(args.dir).expanduser()
    app_dir.mkdir(parents=True, exist_ok=True)

    today = date.today().isoformat()
    filename = f"{today}-{safe(args.company)}-{safe(args.role)}.md"
    path = app_dir / filename
    if path.exists():
        print(f"record already exists, not overwritten: {path}")
        return 2
    for existing in app_dir.glob("*.md"):
        if args.company in existing.name and args.role in existing.name:
            print(f"possible duplicate record exists: {existing}")
            return 2

    lines = [
        f"# {args.company} {args.role}",
        "",
        f"- 投递时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"- 状态：{args.status}",
    ]
    if args.platform:
        lines.append(f"- 平台：{args.platform}")
    if args.location:
        lines.append(f"- 工作地点：{args.location}")
    if args.deadline:
        lines.append(f"- 截止日期：{args.deadline}")
    if args.credential:
        lines.append(f"- 凭证：{args.credential}")
    if args.note:
        lines.append(f"- 备注：{args.note}")
    lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"created: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
