# Aschenbrenner | アッシェンブレナー投資研究

市場価格が織り込む期待と一次開示が示す現実を比較し、判断の根拠と反証条件を別の企業にも使える形で残す。

[MISSION｜研究の目的・不変条件・完了基準](MISSION.md)  
[初回研究ノート｜Letter 5のNVIDIA・メモリ比較とSymbotic](research/cash-before-obsolescence.md)

## 新しい対象の研究

[9軸の契約](contract.md)を確認し、[4層のテンプレート](templates/index.md)を使う。既存メカニズムと制約を先に照合し、企業固有の条件だけを追加する。

定量結果は [valuation_gap](models/marts/valuation_gap.sql) を参照する。評価余裕は時価総額で正規化する。現状は一定の超過FCFEを仮定する部分モデルであり、需給の動学と相対判断は未完成である。

## 知識を必要な分だけ引く

```sh
mise run ctx -- map
mise run ctx -- find '増産' --limit 3 --budget 1500
mise run ctx -- open mechanisms/lead-time-bottleneck.md
mise run ctx -- related mechanisms/lead-time-bottleneck.md --hops 2
mise run ctx -- evidence source-3 --doc research/cash-before-obsolescence.md
```

まず本文なしで候補を絞り、`open <path>#<slug>` で見出し1つだけ読みます。出力上限はUTF-8バイト数。留保や出典を切り落とす代わりに、収まらない項目は丸ごと省きます。過去検索には `--ref` と `--as-of` を併用し、判断日より前のコミットと日時が確認できる出典に絞ります。索引はGitから再生成できるDuckDBファイル。定常時にノートを読み直さず、検索や索引でモデルを使いません。旧 `find` もこの経路に接続します。本文の語句は索引せず、ID・別名・見出しの手前で使うタイトルや要約から探します。定量結果を自動で添える `pack` は未実装です。

## 構造化知識の再生成

[生成された知識索引](generated/index.md) から仮説・制約・比較ケースを読めます。追記・修正は `seeds/` に行い、`mise run render` で生成します。既存の研究解釈は `research/` の著作物として残します。CIと `mise run render -- --check` は入力の不備と生成物の手編集を検出します。生成物に実行時刻は入らず、同じ出力は書き直しません。

## 研究Vault

Obsidianの「フォルダを保管庫として開く」で、このリポジトリを開きます。[研究の入口](index.md) から同じノートをGitHubでも読めます。Obsidianでは[比較一覧](research/comparisons.base)も使えます。研究ノートは `research/` に置き、 [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) を使います。Vault用の複製やプラグインは不要です。

```sh
mise run check   # mise と Lean 4（elan＋lean-toolchain）が必要
```

lintはローカルの出典ID・URL・証拠区分・日付を確認します。Leanの規則は、日付しか分からない証拠を判断当日以降に採用しないことだけを扱います。出典の内容、価格の正しさ、主張の妥当性を証明するものではありません。OKFノートとdbt入力を問いIDで結び、判断日（排他的）と採用可能な最終日（包含）のずれをlintで止めます。[dbtモデル](models/marts/comparison_readiness.sql) は価格欠測を `hold` にします。半導体の共通事実の正本は[既存のデータ基盤](https://github.com/KAFKA2306/semiconductor-earnings-model/blob/main/docs/data-sources.md)のままです。

初版の進捗：[原典再現 #5](https://github.com/KAFKA2306/aschenbrenner/issues/5) · [反証と異常系 #6](https://github.com/KAFKA2306/aschenbrenner/issues/6) · [未論及企業への移植 #7](https://github.com/KAFKA2306/aschenbrenner/issues/7)

公開資料を使う非公式の独立研究です。レオポルド・アッシェンブレナー本人およびSituational Awareness LPとの関係はありません。
