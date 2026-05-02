---
name: novel-light-continuity-sweep
description: Use near the end of a prose drafting pass to catch obvious local continuity issues. This is not a full canon audit or merge-safety review.
---

# Novel Light Continuity Sweep

## Purpose

Catch obvious continuity problems in the current scene or chapter before handoff.

This is a light prose-support check, not a canon gate.

## Scope

Check only:

- the current `storytexts/*.txt`
- adjacent storytexts if relevant
- directly referenced plot files
- directly referenced character files
- directly referenced world files

Do not scan the whole project unless explicitly asked.

## Check

Look for obvious issues in:

- Timeline and order
- Location
- Character knowledge
- Possessions and objects
- Injuries, costs, consequences
- Relationship state
- POV limits
- established ability/world rules
- setup/payoff within the current or nearby chapter

## Do not

- decide accept/reject
- approve merge to canon
- rewrite canon files
- expand the audit into every file
- perform speculative deep lore analysis

## Output

For each issue:

- issue
- location
- conflicting source or reason
- severity: minor / moderate / needs review
- prose-level fix
- whether Codex/human should review

End with:

- Safe for drafting handoff: yes / no / needs human look
