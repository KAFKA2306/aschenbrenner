# AGENTS.md

目的・制約・停止条件は [MISSION.md](MISSION.md)、設計の出典と適用限界は [BIBLES.md](BIBLES.md) を参照する。

## 正本と実行の境界

- 半導体の共通事実は [semiconductor-earnings-model の正本と公開契約](https://github.com/KAFKA2306/semiconductor-earnings-model/blob/main/docs/data-sources.md) を読み取り専用で参照する。公開判断には上流が Gold と定義した適格データを使い、事実ID・上流の版・公表時点・一次資料の箇所を紐づける。欠測は上流へ戻すか保留する。決算の複製、取得処理の移植、上流への自動書き込みは行わない。
- このリポジトリが所有するのは、問い・成立条件・反証・案件に必要な推定・判断手順・判断履歴。公表時刻と取引判断の締切を比較し、資料の対象期と取得時刻を混同しない。時刻や当時のデータが不明なら判定を止め、過去の予測は後書きしない。
- 価格の織り込みを扱う案件では、同じ株価から複数の成長率・利益率・優位期間を一意に求めることはできない。価格時点、割引率と固定した前提を明記し、変数を一つ逆算するか整合する組の範囲を出す。予測は基準・観測期限・情報の締切を実績判明前に固定する。確率予測の評価と実装の採点は別物とし、後者の独立基盤は増やさない。
- 資産配分・ポジションサイズ・レバレッジ管理・売買執行は扱わない。原典の記述を独立に確認された事実として扱わず、実績と反例用の仮想入力の流入経路を分ける。欠測・反証・取得失敗を混同しない。
- 確立済みの判断手順の通常運用ではモデルを呼び出さない。新しい仮説や判断構造の探索とは区別する。変わった根拠だけを扱う。訂正と取消は対象イベントを明示し、同一イベントIDの再取得で二重計上しない。再現時は情報時点・規則版・実行パラメータを固定する。無変更の文書のLLM再読、採点専用ジョブ、定期ジョブの追加を前提としない。dbtを使う箇所は既存の構造化データ変換に限定する。

## 自律運用と単一ブランチ

- 調査、実装、必要な検証、修正、反映まで自律的に完遂する。可逆的な作業は確認待ちで止めず、人間にしか提供できない情報・権限・判断が必要な場合だけ、具体的な阻害要因を示す。
- 永続ブランチは `main` の一本のみとする。新規作業ブランチやPRを作らず、最新のmainを基準に変更し、必要な検証を通して直接反映する。競合時は最新状態を再取得して整合させ、他者の変更を上書きしない。保護規則を迂回しない。
- 既存の作業ブランチは固有の成果をmainへ統合または不要と判断した根拠を残した後に廃止する。

## リポジトリの構造契約

- README は人間の入口、MISSION は目的、AGENTS は規約、BIBLES は原典索引、Issue は仕事、Git は変更履歴とする。既存の研究ノートは `research/` に置き、同じ Markdown を Obsidian から開く。別 Vault へ複製しない。
- 知識の単位は問い・仮説・証拠・反証・判断。安定した識別子、対象、比較先、判断締切、規則版、一次資料の URL と該当箇所を結ぶ。OKF は公式仕様を確認して既存ノートを移行し、独立した知識台帳を作らない。
- 定量変換は dbt の `models/staging/`、必要な中間変換は `models/intermediate/`、判断の出力は `models/marts/` に置く。上流の事実は参照し、案件固有の推定と仮想入力を区別する。粒度・キー・単位・欠損・情報締切をモデル契約で定める。構成は [dbt 公式ガイド](https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview) に従う。
- 実行入口は mise に統一する。lint と dbt のテストを既存 CI から実行し、形式証明が必要で通常の型・制約・テストでは足りない不変条件に限り Lean 4 を採用する。空のディレクトリや未使用の基盤は作らない。
- 最初の縦断実装は既存の NVIDIA・メモリ比較を対象とし、価格不足による保留を維持したまま証拠から判断まで再現する。反証・訂正・取消・欠損・無差分再実行を確認してから別対象へ展開する。実装の進捗は既存 Issue #5〜#7 に集約する。
- 共通設計・運用規約は [Kafstyler](https://github.com/KAFKA2306/kafstyler/blob/main/AGENTS.md) を参照し、案件固有の契約だけをここに残す。

## 判断の型と不変条件

設計根拠は [Kafstyler 聖典](https://github.com/KAFKA2306/kafstyler/blob/main/BIBLES.md) の「知識とデータ」「ドメイン・型・境界」「根拠と判断」「減算による解決」とする。

| 型 | 粒度・必須情報 |
| --- | --- |
| Question | 一つの比較問題。対象、代替案（見送りを含む）、評価期限、情報締切、評価尺度。 |
| Hypothesis | 一つの検証可能な因果仮説。問いへの参照、成立条件、反証条件、観測期限。 |
| Evidence | 一つの観測または外部主張の一版。出典、引用箇所、公表時点、対象期間、単位、事実・主張・推定の区別。 |
| Estimate | 一つの規則版・前提集合による推定。入力参照、計算規則、単位、適用範囲。 |
| Judgment | 一つの問い・情報締切・規則版・入力集合による比較結果。支持・反証・保留、根拠参照、次の観測条件。 |

- [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html) と [DDD Reference](https://www.domainlanguage.com/ddd/reference/) に従い、型と関係を業務上の問いから定義する。Markdown は説明、構造化データは計算入力を所有し、同じ事実を二重管理しない。
- [Kimball Grain](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/) に従い、粒度の異なる値を無条件に結合しない。[PROV-O](https://www.w3.org/TR/prov-o/) に従い、根拠、計算、実行主体を区別する。
- [Parse, don't validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) と [Design by Contract](https://doi.org/10.1109/2.161279) に従い、境界で必須情報・単位・時点・参照を検査する。欠測はゼロに変換せず保留する。訂正・取消後の有効な根拠のみで判断する。
- [YAGNI](https://martinfowler.com/bliki/Yagni.html) に従い、上記の型を使う実案件が生じた順に実装する。抽象基底クラス、独立したオントロジーサーバー、重複した検証基盤は導入しない。
