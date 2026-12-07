#!/usr/bin/env python3
"""Initialize the job application workspace. Never overwrites existing files."""
import json
import sys
from pathlib import Path

BASE = Path.home() / "workspace"
APP_DIR = BASE / "applications"
BATCH_DIR = APP_DIR / "batch"
FILES_DIR = BASE / "user" / "files"
SKILL_DIR = Path(__file__).resolve().parent.parent

BLOCKERS_TEMPLATE = """# 待处理难点（批量投递中先跳过的，最后集中让用户处理）

原则：难处理的先跳过、汇总到这里，最后集中处理。用户尽量少参与，能由助手独立完成的都由助手做。单个岗位卡住超过约 10 分钟就挂起，去投下一个。

## 条目格式

- 公司 / 岗位：
- 入口：
- 截止日期：
- 卡在哪一步：
- 已尝试：
- 需要用户做什么：
- 草稿位置（有就写）：

---
"""

CANDIDATES_TEMPLATE = """# 候选岗位清单

| 公司 | 岗位 | 地点 | 截止日期 | 入口 | 状态 |
| --- | --- | --- | --- | --- | --- |
"""


def write_if_missing(path: Path, content: str) -> str:
    if path.exists():
        return f"exists, kept: {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return f"created: {path}"


def main() -> int:
    results = []
    APP_DIR.mkdir(parents=True, exist_ok=True)
    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    FILES_DIR.mkdir(parents=True, exist_ok=True)

    results.append(write_if_missing(BATCH_DIR / "待处理难点.md", BLOCKERS_TEMPLATE))
    results.append(write_if_missing(BATCH_DIR / "候选岗位清单.md", CANDIDATES_TEMPLATE))

    resume_path = FILES_DIR / "my_resume.json"
    if resume_path.exists():
        results.append(f"exists, kept: {resume_path}")
    else:
        template = SKILL_DIR / "references" / "resume-json-template.json"
        data = json.loads(template.read_text(encoding="utf-8"))
        resume_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        results.append(f"created from template (fill it in): {resume_path}")

    for line in results:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
