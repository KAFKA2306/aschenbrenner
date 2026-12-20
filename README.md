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
- [ASIへのハードベット（構造化）](generated/asi-hard-bet.md) / [研究ノート](research/asi-hard-bet.md)
- [ビッグテーマ・レーダー](generated/theme-radar.md) / [研究インデックス](index.md) / [2026-11-24 判断根拠](research/big-themes.md)
- [生成知識の入口](generated/index.md)（旗艦: [ロボットのかしこさ](generated/theme-robot-intelligence.md)）
- [MISSION](MISSION.md) / [contract](contract.md) / [BIBLES](BIBLES.md) / [AGENTS](AGENTS.md)

## 出発点（Letter 5, 2026-11-24 の5転換）

1. **Loop 1 RSI**: 2027年にアルゴリズム進歩約1.5 OOM/年、計約2.0 OOM/年。計算量は事後学習・RL・推論へ移行（4Q26でラボの約87%）。
2. **物理RSIとロボット**: 2028年以降、チップ設計・ロボット建屋へ波及。汎用物理知能が鍵。
3. **ボトルネック連鎖と代替**: HBM/DRAM不足→NAND/HBF・光接続、ガスタービン3年超→燃料電池、固定長期→変動価格スポット `$/kWh`。
4. **フロンティア陳腐化**: 直近6か月モデルが売上8割超。ASIはIP・人的資本・経営・物理資本を陳腐化させ実質割引率を押上げる。
5. **ペーシングと全面停止の非対称性**: 安全ペーシング約2倍減速、全面停止テール約10%。市場は0.3x–0.6x年の弱気を織り込むと原典は主張。

## 構造と境界

- **正本**: `seeds/`（`asi_bet*.csv`, `themes.csv`, `theme_*.csv`, `causal_hypotheses.csv`, `upstream_data_gaps.csv`）。生成物 `generated/` は手編集禁止。
- **検証**: `mise run check`（`Judgment.lean`, `Causal.lean`, `lint_research.py`, `render_knowledge.py --check`, `test_upstream_issues.py`, `dbt build`）。
- **外部参照**: `mise run semiconductor-check --as-of 2026-11-15`（上流 Gold API 読み取り専用）。
- **欠測連携**: `mise run upstream-issues`（ドライランのみ。`--apply` は外部起票になるため明示指示なく実行しない）。
- **原典外テーマ追加**: [templates/theme-brief.md](templates/theme-brief.md) と [contract.md](contract.md) に従いコード変更なしで `seeds/` へ追加。
- **追跡Issue**: [#5](https://github.com/KAFKA2306/aschenbrenner/issues/5) 原典再現 · [#6](https://github.com/KAFKA2306/aschenbrenner/issues/6) 反証・異常系 · [#7](https://github.com/KAFKA2306/aschenbrenner/issues/7) Symbotic移植 · [#8](https://github.com/KAFKA2306/aschenbrenner/issues/8) ASIハードベット · [#9](https://github.com/KAFKA2306/aschenbrenner/issues/9) ロボット検証 · [#10](https://github.com/KAFKA2306/aschenbrenner/issues/10) 原典外テーマ。

公開資料を使う非公式の独立研究です。レオポルド・アッシェンブレナー本人および Situational Awareness LP との関係はありません。
