#!/usr/bin/env python3
"""Create a new novel directory scaffold.

Recommended usage:
    git checkout -b <slug>/canon
    python scripts/new_novel.py <slug> --title "Title"
"""
from __future__ import annotations

import argparse
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOVELS = ROOT / "novels"
SLUG_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]*$")


def run_git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def current_branch() -> str | None:
    result = run_git("branch", "--show-current")
    if result.returncode != 0:
        return None
    return result.stdout.strip() or None


def write(path: Path, content: str, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new novel scaffold.")
    parser.add_argument("slug", help="Novel slug, e.g. my-novel")
    parser.add_argument("--title", default=None, help="Novel title")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing template files")
    parser.add_argument("--allow-main", action="store_true", help="Allow running on main/master. Not recommended.")
    args = parser.parse_args()

    slug = args.slug
    title = args.title or slug

    if not SLUG_RE.match(slug):
        print("Invalid slug. Use letters, numbers, dots, underscores, or hyphens.")
        return 1

    branch = current_branch()
    if branch in {"main", "master"} and not args.allow_main:
        print(
            "Refusing to create novel content on main/master.\n"
            f"Run: git checkout -b {slug}/canon\n"
            f"Then: python scripts/new_novel.py {slug} --title \"{title}\""
        )
        return 1

    expected = f"{slug}/canon"
    if branch and branch != expected and not args.allow_main:
        print(f"Warning: current branch is `{branch}`, expected `{expected}`.")
        print("Continuing because this may be an intentional setup step. Use check_branch.py afterwards.")

    base = NOVELS / slug
    today = date.today().isoformat()

    files = {
        "readme.md": f"""# {title}\n\n## 概要\n\nこの作品の概要を書く。\n\n## ログライン\n\n一文で作品を説明する。\n\n## 現在の状態\n\n- 作成日: {today}\n- canonブランチ: `{slug}/canon`\n\n## 注意\n\nこのファイルは作品全体の入口です。詳細な世界設定は`worlds/`、キャラクターは`characters/`、プロットは`plots/`へ分けます。\n""",
        "theme.md": """# Theme\n\n## Core theme\n\nこの作品が最終的に扱う問い。\n\n## Emotional promise\n\n読者にどんな感情を渡すか。\n\n## Anti-theme\n\nこの作品が否定する価値観。\n\n## Motifs\n\n反復して使う象徴、物、風景、言葉。\n""",
        "readertype.md": """# Reader Type\n\n## Primary reader\n\n想定読者。\n\n## Reader wants\n\n読者がこの作品に期待する快楽。\n\n## Reader tolerance\n\n許容される難解さ、暗さ、説明量、テンポ。\n\n## NG\n\nこの読者に対して避けること。\n""",
        "writingstyle.md": """# Writing Style\n\n## POV\n\n一人称/三人称、視点制限、地の文の距離。\n\n## Sentence rhythm\n\n文の長さ、改行、余白、テンポ。\n\n## Dialogue\n\nセリフの癖、沈黙、含み、説明セリフの扱い。\n\n## Description\n\n感覚描写、比喩、固有名詞、説明密度。\n\n## Do not\n\nAIにやってほしくない文体変更。\n""",
        "decisions.md": f"""# Decisions\n\n## Accepted canon decisions\n\n| Date | Branch | Decision | Files affected |\n|---|---|---|---|\n| {today} | `{slug}/canon` | Initial canon scaffold created. | `novels/{slug}/` |\n\n## Rejected proposals\n\n| Date | Branch | Reason |\n|---|---|---|\n\n## Open questions\n\n| Question | Related files | Status |\n|---|---|---|\n""",
        "worlds/world-bible.md": """# World Bible\n\n## Overview\n\n世界の基本説明。\n\n## Locations\n\n主要な場所。\n\n## Social order\n\n社会制度、階層、価値観。\n\n## Technology / magic / special rules\n\n作品固有の仕組み。詳細な法則は`laws.md`にも記録する。\n""",
        "worlds/laws.md": """# Laws\n\n## Hard rules\n\n破ってはいけない世界法則。\n\n## Soft rules\n\n例外や曖昧さを許す法則。\n\n## Unknowns\n\nまだ決めないこと。\n""",
        "worlds/timeline.md": """# Timeline\n\n## Before story\n\n物語開始前の出来事。\n\n## Main story\n\n本編の時系列。\n\n## Open timeline issues\n\n未確定の時系列問題。\n""",
        "worlds/glossary.md": """# Glossary\n\n| Term | Meaning | Status |\n|---|---|---|\n""",
        "characters/index.md": """# Characters\n\n| Name | Role | First appearance | Notes |\n|---|---|---|---|\n""",
        "plots/series-outline.md": """# Series Outline\n\n## Premise\n\n作品全体の前提。\n\n## Structure\n\n全体構成。\n\n## Ending direction\n\n結末の方向性。\n""",
        "plots/arc-001.md": """# Arc 001\n\n## Purpose\n\nこの章・篇の役割。\n\n## Beats\n\n- 導入\n- 転換\n- 危機\n- 決着\n\n## Payoff\n\n読者に渡す感情・情報・変化。\n""",
        "plots/chapter-001.md": """# Chapter 001\n\n## Scene goal\n\nこの章で達成すること。\n\n## POV\n\n視点人物。\n\n## Conflict\n\n衝突。\n\n## Ending hook\n\n次章へ引っ張る要素。\n""",
        "storytexts/.gitkeep": "",
        "reviews/.gitkeep": "",
    }

    for rel, content in files.items():
        write(base / rel, content, args.overwrite)

    print(f"Created novel scaffold: novels/{slug}/")
    print("Next:")
    print(f"  python scripts/check_required_files.py {slug}")
    print(f"  git add novels/{slug}")
    print(f"  git commit -m \"Initialize {slug} canon\"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
