# Aschenbrenner | アッシェンブレナー投資研究

市場価格が織り込む期待と一次開示が示す現実を比較し、判断の根拠と反証条件を別の企業にも使える形で残す。

[MISSION｜研究の目的・不変条件・完了基準](MISSION.md)  
[研究の入口｜原典再現・転用・研究の追加](index.md)

定量結果は [valuation_gap](models/marts/valuation_gap.sql)、相対判定は [relative_decision](models/marts/relative_decision.sql) と [regime_robustness](models/marts/regime_robustness.sql) を参照する。評価余裕は評価基準（`equity_fcfe` の時価総額または `ev_fcff` の事業価値）で正規化する。期間別キャッシュフロー計画（`entity_cashflow_schedule`）と需給動学（`int_constraint_supply_dynamics`）および反証グラフの枠組みは実装済みだが、実在企業の価格比較に必要な事業基準価値・撤退費用・物理原単位の一次開示が未揃いのため、現行案件の判定は `hold` としている。

## 知識を必要な分だけ引く

```sh
mise run ctx -- map
mise run ctx -- find '増産' --limit 3 --budget 1500
mise run ctx -- open generated/lead-time-bottleneck.md
mise run ctx -- related generated/lead-time-bottleneck.md --hops 2
mise run ctx -- evidence source-3 --doc research/cash-before-obsolescence.md
```

まず本文なしで候補を絞り、`open <path>#<slug>` で見出し1つだけ読みます。出力上限はUTF-8バイト数。留保や出典を切り落とす代わりに、収まらない項目は丸ごと省きます。過去検索には `--ref` と `--as-of` を併用し、判断日より前のコミットと日時が確認できる出典に絞ります。索引はGitから再生成できるDuckDBファイル。定常時にノートを読み直さず、検索や索引でモデルを使いません。本文の語句は索引せず、ID・別名・見出しの手前で使うタイトルや要約から探します。

## 構造化知識の再生成

[生成された知識索引](generated/index.md) から仮説・制約・比較ケースを読めます。追記・修正は `seeds/` に行い、`mise run render` で生成します。人が書く解釈は `research/` に残し、構造化された判断・数値は転記せず正本を参照します。変更履歴はGitに残します。CIと `mise run render -- --check` は入力の不備と生成物の手編集を検出します。生成物に実行時刻は入らず、同じ出力は書き直しません。

## 研究Vault

Obsidianの「フォルダを保管庫として開く」で、このリポジトリを開きます。[研究の入口](index.md) から同じノートをGitHubでも読めます。Obsidianでは[比較一覧](research/comparisons.base)も使えます。研究ノートは `research/` に置き、 [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) を使います。Vault用の複製やプラグインは不要です。

```sh
mise run check
```

mise と elan があれば、Lean・出典lint・生成差分・リポジトリ内のCSVを使うdbt/DuckDBのビルドをこの1コマンドで確認できます。公開チェックは外部の財務DBやAPIキーを使いません。Leanは日付境界、優位期間の上限、独立した支持がない場合の非反転など一部の規則を扱い、出典や価格の正しさを証明するものではありません。OKFノートとdbt入力を問いIDで結び、判断日（排他的）と採用可能な最終日（包含）のずれをlintで止めます。[dbtモデル](models/marts/comparison_readiness.sql) は価格欠測を `hold` にします。半導体の共通事実の正本は[既存のデータ基盤](https://github.com/KAFKA2306/semiconductor-earnings-model/blob/main/docs/data-sources.md)のままです。

初版の進捗：[原典再現 #5](https://github.com/KAFKA2306/aschenbrenner/issues/5) · [反証と異常系 #6](https://github.com/KAFKA2306/aschenbrenner/issues/6) · [未論及企業への移植 #7](https://github.com/KAFKA2306/aschenbrenner/issues/7)

公開資料を使う非公式の独立研究です。レオポルド・アッシェンブレナー本人およびSituational Awareness LPとの関係はありません。
