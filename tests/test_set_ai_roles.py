from __future__ import annotations

import shutil
import unittest
import uuid
from pathlib import Path

from scripts.set_ai_roles import apply_role_preset, render_role_preset

TMP_ROOT = Path(__file__).resolve().parent / ".tmp"


def make_tmp_dir() -> Path:
    path = TMP_ROOT / uuid.uuid4().hex
    path.mkdir(parents=True)
    return path


class SetAiRolesTests(unittest.TestCase):
    def test_render_role_preset_combines_selected_templates(self) -> None:
        root = make_tmp_dir()
        try:
            roles = root / "templates" / "ai-roles"
            roles.mkdir(parents=True)
            (roles / "writer.md").write_text("## Writer\n\n- Draft prose.\n", encoding="utf-8")
            (roles / "reviewer.md").write_text("## Reviewer\n\n- Check canon.\n", encoding="utf-8")

            rendered = render_role_preset(root, ["writer", "reviewer"])
        finally:
            shutil.rmtree(root)

        self.assertIn("## Writer", rendered)
        self.assertIn("- Draft prose.", rendered)
        self.assertIn("## Reviewer", rendered)
        self.assertIn("- Check canon.", rendered)

    def test_apply_role_preset_replaces_only_marked_block(self) -> None:
        root = make_tmp_dir()
        try:
            target = root / "AGENTS.md"
            target.write_text(
                "before\n"
                "<!-- BEGIN AI ROLE PRESET -->\n"
                "old\n"
                "<!-- END AI ROLE PRESET -->\n"
                "after\n",
                encoding="utf-8",
            )

            apply_role_preset(target, "new role\n")

            result = target.read_text(encoding="utf-8")
        finally:
            shutil.rmtree(root)

        self.assertEqual(
            result,
            "before\n"
            "<!-- BEGIN AI ROLE PRESET -->\n"
            "new role\n"
            "<!-- END AI ROLE PRESET -->\n"
            "after\n",
        )

    def test_apply_role_preset_rejects_unmarked_file(self) -> None:
        root = make_tmp_dir()
        try:
            target = root / "CLAUDE.md"
            target.write_text("no role markers\n", encoding="utf-8")

            with self.assertRaises(ValueError):
                apply_role_preset(target, "role\n")
        finally:
            shutil.rmtree(root)


if __name__ == "__main__":
    unittest.main()
