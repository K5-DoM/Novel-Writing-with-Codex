#!/usr/bin/env python3
"""Sync .claude/skills to .agents/skills.

Use this when a skill is edited for Claude and should be mirrored for Codex.
"""
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / ".claude" / "skills"
DST = ROOT / ".agents" / "skills"


def main() -> int:
    if not SRC.exists():
        print("No .claude/skills directory found.")
        return 1
    DST.mkdir(parents=True, exist_ok=True)
    for skill_dir in SRC.iterdir():
        if not skill_dir.is_dir():
            continue
        target = DST / skill_dir.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(skill_dir, target)
        print(f"Synced {skill_dir.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
