---
name: novel-canon-gate
description: Novel canon/proposal branch guard. Use before editing or merging novel files to check branch, canon impact, review notes, and accepted decisions.
---

# Novel Canon Gate

## Goal

canonを真実、proposalを仮説として扱い、AIの勝手な確定・矛盾・main直編集を防ぐ。

## Minimal reads

1. `AGENTS.md` and/or repo `README.md`
2. `git branch --show-current` and `git status --short` if tools are available
3. `novels/<slug>/readme.md`
4. `novels/<slug>/decisions.md` if present
5. Only files touched or directly relevant

## Rules

- `main`に小説本文・確定設定を追加しない。
- novel contentは `<slug>/canon` または `<slug>/proposal/<type>/<topic>` で扱う。
- proposalは必ず `<slug>/canon` から切る。
- `storytexts/*.txt` は本文のみ。設定・レビュー・判断は `.md`。
- canon変更は明示依頼がある場合だけ。勝手に既存canonを上書きしない。
- merge前に別AIまたは別passでreview noteを作る。

## Workflow

1. Identify `slug`, branch, task type: world / character / plot / storytext / style / review.
2. Classify change: new canon / canon extension / canon revision / draft only / style only.
3. Check touched files against branch and path rules.
4. List implied new facts. If accepted, they must enter `decisions.md` or the proper canon file.
5. For merge readiness, require `$novel-continuity-audit` results.

## Compact output

```text
Branch: OK/NG - <reason>
Scope: <slug>/<type>/<topic>
Touched: <files>
Canon impact: none / extension / revision
Implied facts: <short list>
Review needed: yes/no
Verdict: proceed / revise branch / stop
```
