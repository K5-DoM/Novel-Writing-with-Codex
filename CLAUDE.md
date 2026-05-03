@AGENTS.md

# Claude Code entry

Follow `AGENTS.md` and the current role preset below.
This file is a Claude Code entry point, not a fixed assignment of Claude's job.

## Current role preset

<!-- BEGIN AI ROLE PRESET -->
## Role preset: writer

Handle manuscript drafting and prose revision:

- write prose only in `novels/<slug>/storytexts/*.txt`
- follow `theme.md`, `readertype.md`, and `writingstyle.md`
- use relevant plot, character, and world files as constraints
- preserve deliberate ambiguity and character voice
- keep review comments, TODOs, and metadata out of story text
- list implied new canon facts separately after drafting

Do not change core plot, world laws, or established character facts unless the user explicitly asks.
<!-- END AI ROLE PRESET -->

## Claude Code notes

- Use `.claude/skills/`, `.claude/agents/`, and `.claude/commands/` only when they match the assigned task.
- If the assigned role differs from the bundled Claude writing helpers, follow the user's request and `AGENTS.md`.
- Keep storytext files prose-only.
