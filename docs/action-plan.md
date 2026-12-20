# 実行アクションプラン（単一正本）

手書きの滞留一覧は持たず、`mise run ctx actions --limit 10` を情報価値順（VOI）の正本とする。

## 初見読者の3ステップ導線

1. **Letter 5 再現・反証**: `mise run ctx pack memory-and-inference-compute --as-of 2026-11-24`（`generated/theme-memory-and-inference-compute.md` / `research/cash-before-obsolescence.md`）。
2. **ロボット・原典外テーマ検証**: `mise run ctx pack robot-intelligence` → `mise run ctx pack agent-commerce-gateways`（コード変更ゼロの受け入れ手順は `templates/theme-brief.md`）。
3. **正負・反証・不変条件確認**: `mise run check`（Lean 2本・lint・render差分・Python unittest・dbt 全件）。

## 0トークン確認コマンド

| 目的 | コマンド |
| --- | --- |
| 全体地図 | `mise run ctx map` |
| 意味単位パック（`as_of`再現） | `mise run ctx pack <id> --as-of YYYY-MM-DD` |
| VOI順アクション | `mise run ctx actions --limit 8` |
| 上流欠測ドライラン | `mise run upstream-issues`（`--apply` 実行なし） |
| 全検証 | `mise run check` |

## Issue #5〜#10 の現在地（一次開示完了まで open 維持）

- **#5 Letter 5 原典再現**: HBM・電力・現金回収の主張を一次開示と `as_of` で照合中。
- **#6 反証と異常系**: 訂正・取消・欠損・未来情報・正例昇格の自動検証を継続監査。
- **#7 Symbotic 移植**: 同一境界・制約分離を Symbotic 一次資料へ移植。
- **#8 ASI ハードベット**: `asi_bet_claims` の観測・反証を一次証拠で更新。
- **#9 ロボット（旗艦）**: BOM採用型番・合格品能力・納期・価格・拠点別導入工数・介入時間・受入後現金の一次確認待ち。
- **#10 原典外テーマ**: 技術変化→制約→利益移動→反証条件が揃う候補のみコード変更なしで追加。

## 上流欠測境界

欠測は `seeds/upstream_data_gaps.csv` に記録し、`mise run upstream-issues` で本文を確認のうえ `semiconductor-earnings-model` のデータ契約へ返す。明示指示なしに `--apply` で外部 Issue を起票しない。

## 外部シグナル選別ルール（低トークン運用）

- **採用**: 一次開示（IR/公式発表/SEC）、四半期FCF、確定計算契約、検証済みトークン単価・GPU賃料系列のみ `seeds/` に追記する。
- **除外**: 週末24/7パープの薄い価格ティック（例: `liquid.trade` の `OAI`/`ANT` 合成価格）や本文のないXティザー（例: 一次開示の裏付けがない `$ANT $ORCL` 煽り）は記録しない。
- **区別**: セルサイドの代理指標（例: Citadel Securities *Leaning Bull-ai-sh*）は `external_claim` 扱いとし、Forward P/E倍率圧縮（39.6x→18.3x）と株価下落、Rampカード支出代理と監査済み売上を混同しない。
