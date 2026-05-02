#!/usr/bin/env python3
"""Create a proposal branch from <slug>/canon."""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALID_CATEGORIES = {
    "world": "world",
    "worlds": "world",
    "character": "character",
    "characters": "character",
    "plot": "plot",
    "plots": "plot",
    "storytext": "storytext",
    "storytexts": "storytext",
    "style": "style",
}
SLUG_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]*$")
TOPIC_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]*$")


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if check and result.returncode != 0:
        print(result.stdout.strip())
        print(result.stderr.strip())
        raise SystemExit(result.returncode)
    return result


def branch_exists(name: str) -> bool:
    return git("rev-parse", "--verify", name, check=False).returncode == 0


def working_tree_clean() -> bool:
    result = git("status", "--porcelain", check=False)
    return result.returncode == 0 and not result.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Create proposal branch from <slug>/canon.")
    parser.add_argument("slug", help="Novel slug")
    parser.add_argument("category", choices=sorted(VALID_CATEGORIES), help="world/character/plot/storytext/style")
    parser.add_argument("topic", help="Topic slug, e.g. chapter-001-draft")
    parser.add_argument("--allow-dirty", action="store_true", help="Allow creating branch with uncommitted changes")
    args = parser.parse_args()

    if not SLUG_RE.match(args.slug):
        print("Invalid novel slug.")
        return 1
    if not TOPIC_RE.match(args.topic):
        print("Invalid topic. Use letters, numbers, dots, underscores, or hyphens.")
        return 1

    category = VALID_CATEGORIES[args.category]
    canon = f"{args.slug}/canon"
    proposal = f"{args.slug}/proposal/{category}/{args.topic}"

    if not branch_exists(canon):
        print(f"Canon branch `{canon}` does not exist.")
        print(f"Create it first: git checkout -b {canon}")
        return 1

    if branch_exists(proposal):
        print(f"Proposal branch already exists: {proposal}")
        return 1

    if not args.allow_dirty and not working_tree_clean():
        print("Working tree is not clean. Commit or stash changes first, or use --allow-dirty.")
        return 1

    git("checkout", canon)
    git("checkout", "-b", proposal)
    print(f"Created proposal branch: {proposal}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
