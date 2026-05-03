#!/usr/bin/env python3
"""Apply role presets to AGENTS.md and CLAUDE.md."""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROLES_DIR = ROOT / "templates" / "ai-roles"
TARGET_FILES = {
    "codex": "AGENTS.md",
    "agents": "AGENTS.md",
    "claude": "CLAUDE.md",
}
BEGIN = "<!-- BEGIN AI ROLE PRESET -->"
END = "<!-- END AI ROLE PRESET -->"


def parse_roles(value: str) -> list[str]:
    roles = [part.strip() for part in value.split(",") if part.strip()]
    return roles or ["none"]


def render_role_preset(root: Path, roles: list[str]) -> str:
    if roles == ["none"]:
        return "No role preset is applied. Follow the user's explicit task and the repository rules.\n"

    roles_dir = root / "templates" / "ai-roles"
    chunks: list[str] = []
    for role in roles:
        if role == "none":
            if len(roles) > 1:
                raise ValueError("`none` cannot be combined with other roles.")
            return "No role preset is applied. Follow the user's explicit task and the repository rules.\n"
        path = roles_dir / f"{role}.md"
        if not path.is_file():
            available = ", ".join(available_roles(root))
            raise ValueError(f"Unknown role `{role}`. Available roles: {available}")
        chunks.append(path.read_text(encoding="utf-8").strip())
    return "\n\n".join(chunks) + "\n"


def apply_role_preset(target: Path, rendered: str) -> None:
    text = target.read_text(encoding="utf-8")
    start = text.find(BEGIN)
    end = text.find(END)
    if start == -1 or end == -1 or end < start:
        raise ValueError(f"{target} does not contain role preset markers.")

    before = text[: start + len(BEGIN)]
    after = text[end:]
    target.write_text(f"{before}\n{rendered}{after}", encoding="utf-8")


def available_roles(root: Path) -> list[str]:
    roles_dir = root / "templates" / "ai-roles"
    if not roles_dir.exists():
        return ["none"]
    roles = sorted(path.stem for path in roles_dir.glob("*.md"))
    return ["none", *roles]


def apply_target(root: Path, target_name: str, roles_value: str) -> None:
    target = root / TARGET_FILES[target_name]
    rendered = render_role_preset(root, parse_roles(roles_value))
    apply_role_preset(target, rendered)
    print(f"Applied {roles_value} to {target.name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply AI role presets to AGENTS.md and CLAUDE.md.")
    parser.add_argument("--codex", help="Comma-separated roles for AGENTS.md, or none")
    parser.add_argument("--agents", help="Alias for --codex")
    parser.add_argument("--claude", help="Comma-separated roles for CLAUDE.md, or none")
    parser.add_argument("--list", action="store_true", help="List available roles")
    args = parser.parse_args()

    if args.list:
        print("Available roles:")
        for role in available_roles(ROOT):
            print(f"- {role}")
        return 0

    if not args.codex and not args.agents and not args.claude:
        parser.error("Specify --codex/--agents, --claude, or --list.")

    if args.codex and args.agents:
        parser.error("Use either --codex or --agents, not both.")

    if args.codex:
        apply_target(ROOT, "codex", args.codex)
    if args.agents:
        apply_target(ROOT, "agents", args.agents)
    if args.claude:
        apply_target(ROOT, "claude", args.claude)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
