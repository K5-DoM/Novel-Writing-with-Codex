# AI協働小説執筆環境テンプレート

VSCode、git、Claude Code、CodexなどのAIエージェントを使って、小説の設定・プロット・本文を安全に育てるための作業環境です。

このテンプレートはClaude専用でもCodex専用でもありません。
使用者が、Claude、Codex、人間のどれに管理・設計・執筆・レビューを任せるかを自由に決められるようにしています。
同梱されている指示ファイル、role preset、skillsは担当を固定するものではなく、任せたい作業を安全に進めるための部品です。

このテンプレートの基本思想は次の一文です。

> mainは環境、canonは真実、proposalは仮説、skillsは手順、subagentsは担当、reviewsは検問、decisionsは記憶。

## すぐ始める

zipを解凍したら、以下だけでリポジトリとして使い始められます。

```bash
cd ai-novel-workspace
git init
git branch -M main
git add .
git commit -m "Initialize AI novel workspace"
```

最初の作品を作る場合は、mainから直接本文を作らず、作品ごとのcanonブランチを作ってから初期ファイルを生成します。

```bash
git checkout -b my-novel/canon
uv run python scripts/new_novel.py my-novel --title "仮タイトル"
git add novels/my-novel
git commit -m "Initialize my-novel canon"
```

未確定案を書くときは、canonからproposalブランチを切ります。

```bash
uv run python scripts/new_proposal.py my-novel storytext chapter-001-draft
```

上のコマンドは、`my-novel/canon`へ移動してから `my-novel/proposal/storytext/chapter-001-draft` を作成します。

## ファイル形式

- 本文: `novels/<slug>/storytexts/*.txt`
- 設定・プロット・キャラクター・レビュー: `.md`
- mainには作品本文や確定設定を置かない
- mainにはこの環境、AI指示、scripts、templates、空の`novels/`だけを置く

## ブランチ規則

| 用途 | ブランチ名 |
|---|---|
| 確定した設定・本文 | `<novel-slug>/canon` |
| 未確定の世界・法則設定 | `<novel-slug>/proposal/world/<topic>` |
| 未確定のキャラクター設定 | `<novel-slug>/proposal/character/<topic>` |
| 未確定のプロット | `<novel-slug>/proposal/plot/<topic>` |
| 未確定の本文 | `<novel-slug>/proposal/storytext/<topic>` |
| 文体実験 | `<novel-slug>/proposal/style/<topic>` |

proposalは必ず`<novel-slug>/canon`から切ります。mainから直接proposalを切らないでください。

## 作品ディレクトリ構成

`scripts/new_novel.py`で次の構成が作られます。

```text
novels/<novel-slug>/
├─ worlds/
│  ├─ world-bible.md
│  ├─ laws.md
│  ├─ timeline.md
│  └─ glossary.md
├─ plots/
│  ├─ series-outline.md
│  ├─ arc-001.md
│  └─ chapter-001.md
├─ characters/
│  └─ index.md
├─ storytexts/
│  └─ .gitkeep
├─ reviews/
│  └─ .gitkeep
├─ decisions.md
├─ theme.md
├─ readertype.md
├─ writingstyle.md
└─ readme.md
```

## AI協働ワークフロー

1. 人間またはAIが、canonブランチからproposalブランチを作る。
2. Draft AIがproposal上で設定・プロット・本文を作る。
3. Draft AIは、追加された暗黙のcanon候補を明示する。
4. Review AIが`novel-canon-gate`や`novel-continuity-audit`で確認する。
5. レビュー結果を`novels/<slug>/reviews/`に保存する。
6. 人間がaccept / revise / rejectを決める。
7. acceptの場合のみ、`decisions.md`へ採用判断を書いてcanonへmergeする。

## AI運用モード

Claude、Codex、人間の担当範囲はプロジェクトごとに決めてください。
次はすべて有効な運用例です。

| モード | 例 |
|---|---|
| Claude単独 | Claude Codeにproposal作成、設定、プロット、本文、レビュー補助まで任せる |
| Codex単独 | Codex CLIにブランチ管理、設計、本文、監査、レビュー補助まで任せる |
| Claude + Codex併用 | 片方が草稿を作り、もう片方が監査・レビュー・改稿を行う |
| 担当分離 | Codexを管理・設計・監査寄り、Claudeを本文・文体・読者反応寄りに使う |

「Codexが管理、Claudeが本文」は推奨しやすいプリセットの一例です。
このテンプレートはその分担を強制しません。
どのAIにどの工程を任せる場合でも、`AGENTS.md`のcanon/proposal/review/decisionsの規約を共通ルールとして扱ってください。

## AI担当の切り替え

`AGENTS.md`と`CLAUDE.md`は、役割そのものではなく各ツールが読む入口です。
担当は`templates/ai-roles/`のrole presetを使って差し替えられます。

利用できるrole preset:

- `manager`: ブランチ、proposal、差分、merge準備
- `planner`: 構想、世界設定、キャラクター、プロット
- `writer`: 本文草稿、改稿、文体調整
- `reviewer`: canon監査、continuity、レビュー
- `allrounder`: 1つのAIに一通り任せる
- `none`: role presetを外し、都度ユーザー指示で動かす

例:

```bash
python scripts/set_ai_roles.py --codex manager,reviewer --claude writer
python scripts/set_ai_roles.py --codex writer --claude manager,reviewer
python scripts/set_ai_roles.py --codex allrounder --claude none
python scripts/set_ai_roles.py --claude allrounder --codex none
```

このスクリプトは`AGENTS.md`と`CLAUDE.md`内のrole presetブロックだけを書き換えます。
本文、canon、proposal、skills本体は変更しません。

## 同梱されているAI用ファイル

- `AGENTS.md`: CodexやAGENTS対応AIが読む入口。共通規約と現在のrole presetを含む
- `CLAUDE.md`: Claude Code用の入口。共通規約を読み込み、現在のrole presetを含む
- `templates/ai-roles/`: AIに割り当てる役割プリセット
- `scripts/set_ai_roles.py`: `AGENTS.md` / `CLAUDE.md`へrole presetを適用する補助スクリプト
- `.claude/rules/`: Claude Code向けの分割ルール
- `.claude/skills/`: Claude Code向けの作業手順
- `.claude/agents/`: Claude Code向けのsubagents
- `.claude/commands/`: Claude Code向けのプロジェクトコマンド
- `.claude-disabled/`: Claudeにも管理・監査を任せたい場合の追加ルール、commands、agents、skills候補
- `.agents/skills/`: Codexが参照する標準skills
- `scripts/`: ブランチ検査、作品初期化、proposal作成、skill同期など

## Claude Codeでの使い方

Claude Codeを使う場合は、このリポジトリ直下で起動してください。`CLAUDE.md`が`AGENTS.md`とrulesを読み込みます。

同梱状態の`CLAUDE.md`には`writer` role presetが入っています。
Claudeに管理、プロット、canon監査まで任せたい場合は、`scripts/set_ai_roles.py`でrole presetを切り替えてください。
`.claude-disabled/`には、Claudeに管理・監査を任せる運用へ広げるときの追加素材候補を置いています。

よく使う流れ:

```text
/novel-proposal-plan my-novel の第1章草稿を作る計画を立てて
```

```text
novel-canon-gate skillを使って、このproposalをmy-novel/canonへmergeしてよいか確認して
```

Claude Codeのhooksにより、編集後に`scripts/check_branch.py`が走る設定になっています。mainで作品本文を編集しているなどの危険な状態を検知します。

## Codexでの使い方

Codexは`AGENTS.md`と`.agents/skills/`を参照する想定です。
同梱状態の`AGENTS.md`にはrole presetを入れていません。
Codexに本文、管理、レビューなどを任せたい場合は、`scripts/set_ai_roles.py`で`AGENTS.md`へrole presetを適用してください。

Claude用skillsとCodex用skillsを同期したい場合:

```bash
uv run python scripts/sync_skills.py
```

## チェックスクリプト

### ブランチ検査

```bash
uv run python scripts/check_branch.py
```

確認すること:

- mainで`novels/<slug>/`配下の作品ファイルを編集していないか
- 作品ファイルの変更ブランチが`<slug>/...`で始まっているか
- proposalブランチが`<slug>/canon`を基点にできているか
- 複数作品を同じブランチで同時編集していないか

### 必須ファイル検査

```bash
uv run python scripts/check_required_files.py my-novel
```

### canonとの差分要約

```bash
uv run python scripts/canon_diff_summary.py my-novel
```

## 運用メモ

- AIに本文を書かせる前に、`theme.md`、`readertype.md`、`writingstyle.md`を必ず埋めてください。
- AIは世界設定とプロットを増やしがちです。新しい事実は必ず「canon候補」として分離してください。
- 本文中にレビューコメントを混ぜないでください。レビューは`reviews/`へ置きます。
- 採用された判断は`decisions.md`へ記録してください。
- 大きな変更は小さなproposalに分けてください。
