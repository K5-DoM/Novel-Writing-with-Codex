# AGENTS.md

## Repository purpose

This repository is an AI-assisted novel writing workspace.
The goal is to grow each novel's canon safely through proposal branches.

Follow the role assigned by the user or by the current role preset.
These rules define safe novel work, not tool ownership.

Use Japanese by default unless the user asks otherwise.

## Non-negotiable rules

- Do not create or edit novel canon directly from `main`.
- Do not create proposal branches from `main`; always branch from `<novel-slug>/canon`.
- Treat `<novel-slug>/canon` as the source of truth.
- Proposal work must not contradict existing canon unless the task explicitly asks to revise canon.
- When writing story text, edit `.txt` files under `novels/<novel-slug>/storytexts/`.
- Use `.md` for all non-storytext materials.
- Do not delete or rewrite established canon without an explicit request.
- Before proposing a merge to canon, run a contradiction check against worlds, characters, plots, and existing storytexts.
- If one AI drafted the proposal, another AI should review it before merge whenever practical.
- Never present invented facts as established canon. Label uncertain facts as proposals or open questions.
- Do not put private user preferences, secrets, API keys, or machine-specific settings into committed files.

## Current role preset

<!-- BEGIN AI ROLE PRESET -->
No role preset is applied. Follow the user's explicit task and the repository rules.
<!-- END AI ROLE PRESET -->

## Branch naming

- Canon: `<novel-slug>/canon`
- World proposal: `<novel-slug>/proposal/world/<topic>`
- Character proposal: `<novel-slug>/proposal/character/<topic>`
- Plot proposal: `<novel-slug>/proposal/plot/<topic>`
- Story text proposal: `<novel-slug>/proposal/storytext/<topic>`
- Style experiment: `<novel-slug>/proposal/style/<topic>`

## Novel directory structure

Each novel should use:

- `worlds/`
- `plots/`
- `characters/`
- `storytexts/`
- `reviews/`
- `decisions.md`
- `theme.md`
- `readertype.md`
- `writingstyle.md`
- `readme.md`

## Required workflow

1. Identify the novel slug and current branch.
2. Read the relevant canon files before drafting.
3. State which files will be changed.
4. Make the smallest coherent change.
5. Summarize canon impact.
6. List any implied new canon facts.
7. If merging is intended, request or perform a separate review by another AI.

## Reading order before drafting

For story, plot, character, or world changes, read relevant files in this order:

1. `novels/<slug>/readme.md`
2. `novels/<slug>/theme.md`
3. `novels/<slug>/readertype.md`
4. `novels/<slug>/writingstyle.md`
5. `novels/<slug>/decisions.md`
6. `novels/<slug>/worlds/`
7. `novels/<slug>/characters/`
8. `novels/<slug>/plots/`
9. Existing `novels/<slug>/storytexts/`

## Review output format

Write review notes under `novels/<novel-slug>/reviews/` on proposal branches.

Use this format:

- Summary
- Files reviewed
- Canon conflicts
- Unresolved uncertainties
- Style issues
- Reader impact
- Recommendation: accept / revise / reject

## Story text rules

- `storytexts/*.txt` contains prose only.
- Do not mix review comments, TODOs, or metadata into story text files.
- Put review comments in `reviews/`.
- Put accepted decisions in `decisions.md`.
- Preserve authorial voice and intentional ambiguity.
- Avoid generic over-polishing.


## Skills

Use skills only when relevant.

- `novel-proposal-plan`: proposal branch planning
- `novel-canon-gate`: pre-merge canon review
- `novel-concept-brief`: concept, theme, reader promise
- `novel-plot-board`: plot and chapter structure
- `novel-character-arc`: character profile and change arc
- `novel-scene-draft`: storytext drafting
- `novel-dialogue-style-pass`: prose/dialogue revision
- `novel-continuity-audit`: continuity check
- `novel-reader-revision`: reader reaction and revision plan
- `novel-foreshadowing-payoff`: plan, insert, audit, and revise setup/payoff threads.
