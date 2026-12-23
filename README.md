# Aschenbrenner | ASIへの賭けから次の時代の投資テーマを定義する研究機関

**AGI は通過点にすぎない。我々は ASI（Artificial Superintelligence）に賭ける。** その大転換が生む投資テーマを、「何が希少になり、利益が誰から誰へ移り、誰が払い、何が陳腐化するのか」まで因果で描く独立研究リポジトリ。個別企業の評価はテーマ確認後の補助層。ASI への賭けは検証前の方向仮説であり、一次事実・主張・推論・未確認を混同しない。

核心の問い: **次の1単位（ロボット1台・計算クラスター・モデル世代・電力・資本投下）を利益が出る状態で動かすために何が足りなくなるか**、**それを解いても誰がタダで配れるか**（残る堀: 顧客チャネル・稼働fleet・現場データ・安全認証・供給制約）。銘柄推奨・資産配分・ポジションサイズ・レバレッジ・売買執行は扱わない。

## クイックスタート（0トークン）

```sh
mise run ctx map                              # 全体の超軽量地図
mise run ctx pack robot-intelligence          # 意味単位・引用・反証・欠損パック
mise run ctx pack memory-and-inference-compute --as-of 2026-11-24
mise run ctx actions --limit 8                # 情報価値順（VOI）アクション
mise run check                                # Lean・lint・render・test・dbt 全検証
```

## 入口

- [実行アクションプラン（Issue #5〜#10・3ステップ導線）](docs/action-plan.md)
- [ロボットBOMの外の4つの賭け（系統接続・計算・OpenAI上場・AIチップ設計）](research/next-big-bets-2026-12-23.md)
- [ASIへのハードベット（構造化）](generated/asi-hard-bet.md) / [研究ノート](research/asi-hard-bet.md)
- [ビッグテーマ・レーダー](generated/theme-radar.md) / [研究インデックス](index.md) / [2026-11-24 判断根拠](research/big-themes.md)
- [生成知識の入口](generated/index.md)（旗艦: [ロボットのかしこさ](generated/theme-robot-intelligence.md)）
- [MISSION](MISSION.md) / [contract](contract.md) / [BIBLES](BIBLES.md) / [AGENTS](AGENTS.md)

## 判断の順序

**大きな変化 → 次に足りなくなる機能・出荷律速 → タダで配る担い手 → 払い手と価値捕捉 → 価格が要求する現金回収 → 現時点の見立て → 強める観測・捨てる条件。** これは原典の結論を写す型ではなく、別産業にも適用する調査順である。Letter 5 と *Situational Awareness* は原文を直接読み、著者が何を見て何を選ばなかったかを再現する教材として扱う。数字・主張は [BIBLES](BIBLES.md) と一次資料で公表時点を確認し、原典の主張を事実へ昇格させない。

このリポジトリ固有の価値は、原典の「制約を先読みし代替を追う」思考をロボット製造へ移し、**完成機の出荷上限を採用型番別の合格品能力 `min(Qᵢ/nᵢ)` で捉え、Unitree と Agility の一次資料から次のIR確認項目まで固定したこと**にある（[ロボットBOM判断](research/robot-bom-shipment-stop-order.md)）。型番別能力・価格条件・現金回収は未開示が残り、見立ての当否は次の一次開示で確かめる。

## 構造と境界

- **正本**: `seeds/`（`asi_bet*.csv`, `themes.csv`, `theme_*.csv`, `causal_hypotheses.csv`, `upstream_data_gaps.csv`）。生成物 `generated/` は手編集禁止。
- **検証**: `mise run check`（`Judgment.lean`, `Causal.lean`, `lint_research.py`, `render_knowledge.py --check`, `test_upstream_issues.py`, `dbt build`）。
- **外部参照**: `mise run semiconductor-check --as-of 2026-11-15`（上流 Gold API 読み取り専用）。
- **欠測連携**: `mise run upstream-issues`（ドライランのみ。`--apply` は外部起票になるため明示指示なく実行しない）。
- **原典外テーマ追加**: [templates/theme-brief.md](templates/theme-brief.md) と [contract.md](contract.md) に従いコード変更なしで `seeds/` へ追加。
- **追跡Issue**: [#5](https://github.com/KAFKA2306/aschenbrenner/issues/5) 原典再現 · [#6](https://github.com/KAFKA2306/aschenbrenner/issues/6) 反証・異常系 · [#7](https://github.com/KAFKA2306/aschenbrenner/issues/7) Symbotic移植 · [#8](https://github.com/KAFKA2306/aschenbrenner/issues/8) ASIハードベット · [#9](https://github.com/KAFKA2306/aschenbrenner/issues/9) ロボット検証 · [#10](https://github.com/KAFKA2306/aschenbrenner/issues/10) 原典外テーマ。

公開資料を使う非公式の独立研究です。レオポルド・アッシェンブレナー本人および Situational Awareness LP との関係はありません。
