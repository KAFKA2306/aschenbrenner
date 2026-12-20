# AGENTS.md

目的・9軸・完成基準は [MISSION](MISSION.md)（AGI の先の ASI へのハードベット、テーマ層が主層、企業・9軸は確認後の補助層）、入出力契約は [contract](contract.md)、原典は [BIBLES](BIBLES.md)、共通規約は [Kafstyler](https://github.com/KAFKA2306/kafstyler/blob/main/AGENTS.md)。

## 運用
- 永続ブランチは `main` のみ。新規ブランチ・PR・worktree・force push・履歴書き換えは禁止。開始/終了時に `git fetch origin main` と clean 確認。
- 仕事は Issue #5〜#10（原典再現・反証・移植・ASIハードベット・旗艦テーマ・原典外テーマ）と新規 Issue で管理。一次開示未完のまま #5〜#10 を閉じない。

## 正本と境界
- 半導体共通事実は [上流 Gold API](https://github.com/KAFKA2306/semiconductor-earnings-model/blob/main/docs/data-sources.md) を読み取り専用参照。複製・自動書き込み禁止。欠測は `seeds/upstream_data_gaps.csv` に記録し上流へ返す（`--apply` で外部 Issue を勝手に作らない）。
- 所有範囲: テーマ（順位・状態・見直しトリガー）・スタック別利益移動・観測/反証条件・仮説・推定・判断履歴。件数・特定テーマの順位をコードやテストに固定しない。
- 事実・外部主張・推定・代理指標・未確認を区別し、数値を捏造しない。訂正・取消は対象IDを明示し二重計上しない。予測の基準・期限・情報締切は判明前に固定。株価から複数未知変数を一意に逆算しない。

## 実装と不変条件
- 定量は dbt、根拠/因果は OKF、形式的不変条件は Lean、入力境界は lint、入口は `mise`。LLM・埋め込みAPI・常駐サービスは使わない。
- 主層: `seeds/asi_bet*.csv`, `theme_bet_links.csv`, `themes.csv`, `theme_*.csv` と `models/marts/asi_bet_*.sql`, `theme_*.sql`。補助層: 因果仮説・制約ノード・適用例・企業/9軸 valuation。賭けからテーマ順位を自動決定しない。
- 原典外テーマは [templates/theme-brief.md](templates/theme-brief.md) と [contract.md](contract.md) でコード変更なしに追加。
- `generated/` は `seeds/` と dbt から決定論生成（手編集禁止・無差分なら書込ゼロ）。入口順は ASIハードベット → テーマ → 原典外受け入れ口 → 補助層。
- `mise run check`（Lean・lint・render `--check`・Python test・dbt build）で不変条件を守る。新証拠なしの再実行で順位・状態・生成物を変えない。
- 0トークン参照は `mise run ctx map` / `pack <id> --as-of YYYY-MM-DD` / `actions`。
