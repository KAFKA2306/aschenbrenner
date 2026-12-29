# 構成境界マップ

この文書は Item #643 の第一段階として、現行の正本と将来の置き場を分類する。ここでは物理ファイルを移動・削除しない。

## Project as Code

| 層 | 現行の正本・入口 | 役割 |
| --- | --- | --- |
| Concept | `MISSION.md`, `AGENTS.md`, `BIBLES.md` | 目的、規約、原典 |
| Definition | `seeds/`, `models/`, `tools/`, `data/decision_history.jsonl`, `Causal.lean`, `Judgment.lean` | 入力、変換、操作、履歴、形式化 |
| Facade | `README.md`, `generated/`, `docs/` | 案内、決定論的派生物、説明・参照 |

## Diataxis

| 分類 | 配置・例 |
| --- | --- |
| tutorials | 初学者を成果まで導く教材（現行配置は要棚卸し） |
| how-to-guides | 手順。`procedures/market-implied-cash.md` 等 |
| reference | `docs/architecture-boundaries.md`、各CLIの `--help`、dbt schema |
| explanation | 背景・判断理由。`research/` |

## dbt 構成境界

| 順序 | 配置 | 状態 |
| --- | --- | --- |
| 入力 | `seeds/` | 現行 |
| 原本整形 | `models/staging/` | 未設、次段階候補 |
| 中間変換 | `models/intermediate/` | 現行 |
| 業務成果 | `models/marts/` | 現行 |
| 検査 | `tests/` と `models/marts/valuation_unit_tests.yml` | 現行 |

## DCAT相当の来歴・配布境界

| 区分 | 含むもの |
| --- | --- |
| raw | 一次資料取得、外部URL、#563 `tools/source_watch.py` 管理下の取得元 |
| inbox (personal) | 隔離 `/tmp` 入力、未整理メモ、`M:\obsidian\aschenbrenner\news` の旧スライス |
| archive | 訂正済み旧版、#565 `data/decision_history.jsonl` の追記履歴 |

これらは論理境界であり、新しい物理ディレクトリを前提にしない。原資料、採用済み知識、訂正履歴の来歴を分けて保持する。

## Wave 1〜3 正規CLI

| CLI | Issue | 入口の責務 |
| --- | --- | --- |
| `tools/knowledge.py select-next` | #559 | 次の調査対象選択 |
| `tools/source_watch.py` | #563 | 取得元・ソース監視 |
| `tools/decision_history.py` | #565 / #587 | 判断履歴の追記・参照 |
| `tools/valuation_check.py` | #564 / #586 | 評価入力の検査 |
| `tools/cycle_runner.py` | #562 | 調査サイクル実行 |
| `tools/home_query.py` | #561 | ホーム向け参照 |

## 物理移行計画と安全条件

| 段階 | 作業 | 完了条件 |
| --- | --- | --- |
| 0. 正本分類 | 本マップで現行入口と論理境界を固定 | 既存配置・参照を変更しない |
| 1. 参照棚卸し | `#560` 旧ニュース経路の重複 0/10 を個別に照合 | 未解消データを保全し、移行元・移行先・件数・識別子を記録 |
| 2. 一括更新準備 | dbt、CI、生成物、ドキュメント、CLI参照を列挙 | 全参照の更新案とロールバック可能な対応表を用意 |
| 3. 小分け移行 | 承認済み単位で移動し参照を同一変更内で更新 | データ損失ゼロを件数・内容・ハッシュ等で確認し、dbt/CI/生成物参照が通る |

旧ニュース経路の重複 0/10 は未解消として扱う。重複解消を推測で行わず、原本と訂正履歴を保持する。移行は全参照を同時に更新でき、データ損失ゼロを確認できる場合に限る。
