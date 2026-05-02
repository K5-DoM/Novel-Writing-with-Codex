---
name: novel-continuity-audit
description: Novel continuity/canon audit. Use before accepting a proposal or after drafting to find timeline, knowledge, object, POV, relationship, and world-rule conflicts.
---

# Novel Continuity Audit

## Goal

proposalや本文草稿がcanonに矛盾していないかを検査する。好みの文体レビューはしない。

## Minimal reads

1. Proposal diff or target files
2. `decisions.md`
3. Relevant `worlds/`, `characters/`, `plots/`
4. Neighboring `storytexts/` only when continuity requires it

Use `git diff <slug>/canon...HEAD` if available.

## Fact ledger

Track only facts relevant to the change:

- Timeline and order
- Location
- Character knowledge
- Possessions and objects
- Injuries, costs, consequences
- Relationship state
- POV limits
- Names, terms, world laws
- Setup/payoff

## Classify findings

- Hard contradiction: canonと両立しない。
- Soft risk: 説明不足だが修正可能。
- Acceptable extension: canonに追加できる。
- Missing decision: 採用時に`decisions.md`等へ記録が必要。

## Compact output

```text
Verdict: accept / revise / reject
Hard contradictions:
Soft risks:
Acceptable extensions:
Missing decisions:
Suggested smallest fixes:
Files reviewed:
```

Keep evidence short: file path + fact summary. Do not quote long passages.
