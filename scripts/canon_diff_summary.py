#!/usr/bin/env python3
"""Show a compact summary of changes from <slug>/canon."""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_git(*args: str, check: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def out(*args: str) -> str:
    return run_git(*args).stdout.strip()


def branch_exists(name: str) -> bool:
    return run_git("rev-parse", "--verify", name).returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize diff from a novel canon branch.")
    parser.add_argument("slug", help="Novel slug")
    parser.add_argument("--base", help="Base branch. Defaults to <slug>/canon")
    args = parser.parse_args()

    base = args.base or f"{args.slug}/canon"
    branch = out("branch", "--show-current") or "HEAD"

    print(f"Current: {branch}")
    print(f"Base:    {base}")

    if not branch_exists(base):
        print(f"\nBase branch `{base}` does not exist. Showing working-tree status instead.\n")
        print(out("status", "--short"))
        return 0

    print("\nChanged files:")
    changed = out("diff", "--name-status", f"{base}...HEAD")
    print(changed or "(no committed diff from base)")

    print("\nWorking tree:")
    status = out("status", "--short")
    print(status or "clean")

    print("\nDiff stat:")
    stat = out("diff", "--stat", f"{base}...HEAD")
    print(stat or "(no committed diff stat)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
