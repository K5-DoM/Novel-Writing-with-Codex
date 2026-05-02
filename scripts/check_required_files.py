#!/usr/bin/env python3
"""Check required files for one or more novel directories."""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOVELS = ROOT / "novels"

REQUIRED_DIRS = [
    "worlds",
    "plots",
    "characters",
    "storytexts",
    "reviews",
]

REQUIRED_FILES = [
    "readme.md",
    "theme.md",
    "readertype.md",
    "writingstyle.md",
    "decisions.md",
    "worlds/world-bible.md",
    "worlds/laws.md",
    "worlds/timeline.md",
    "worlds/glossary.md",
    "characters/index.md",
    "plots/series-outline.md",
]


def existing_slugs() -> list[str]:
    if not NOVELS.exists():
        return []
    return sorted(p.name for p in NOVELS.iterdir() if p.is_dir() and not p.name.startswith("."))


def check_slug(slug: str) -> list[str]:
    base = NOVELS / slug
    missing: list[str] = []
    if not base.exists():
        return [f"novels/{slug}/"]
    for item in REQUIRED_DIRS:
        if not (base / item).is_dir():
            missing.append(f"novels/{slug}/{item}/")
    for item in REQUIRED_FILES:
        if not (base / item).is_file():
            missing.append(f"novels/{slug}/{item}")
    return missing


def main() -> int:
    parser = argparse.ArgumentParser(description="Check required novel files.")
    parser.add_argument("slugs", nargs="*", help="Novel slugs. If omitted, all directories under novels/ are checked.")
    args = parser.parse_args()

    slugs = args.slugs or existing_slugs()
    if not slugs:
        print("check_required_files: no novel directories found")
        return 0

    all_missing: dict[str, list[str]] = {}
    for slug in slugs:
        missing = check_slug(slug)
        if missing:
            all_missing[slug] = missing

    if all_missing:
        print("check_required_files: failed")
        for slug, missing in all_missing.items():
            print(f"\n{slug} missing:")
            for item in missing:
                print(f"- {item}")
        return 1

    print(f"check_required_files: ok ({', '.join(slugs)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
