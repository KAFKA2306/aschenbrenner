# Aschenbrenner | ASIへの賭けから次の時代の投資テーマを定義する研究機関

**AGI は通過点にすぎない。我々は ASI（Artificial Superintelligence）に賭ける。** その大転換が生む次の時代の投資テーマを、コンセンサスが固まる前に「何が希少になり、利益が誰から誰へ移り、誰が払い、何が陳腐化するのか」まで因果で描く研究リポジトリ。確認・反証の観測条件と次の一次資料を先に決め、証拠が変わるたびに見立てと順位を更新する。個別企業の評価は、テーマを確認した後の補助層に置く。ASI への賭けは検証前の方向仮説であり、Letter 5 の主張・確認済みの一次事実・推論・未確認を混同しない。

全テーマを貫く問いは、**次の1単位（ロボット1台、計算クラスター、モデル世代、電力供給、資本投下）を利益が出る状態で動かすために何が足りなくなるか**と、**それを解いても誰がタダで配れるか**である。足りない機能は、顧客が測る成果指標（例：ロボットの稼働1,000時間あたりの人の介入時間）と、無料配布を免れる堀（顧客チャネル・稼働fleet・現場データ・安全認証・供給制約）まで書いて初めて投資仮説になる。

- [ASIへのハードベット（構造化）｜AGIは通過点にすぎない：クレーム・証拠状態・反証条件・テーマ接続](generated/asi-hard-bet.md)
- [ASIへのハードベット研究ノート｜方向仮説の読み方と検証条件](research/asi-hard-bet.md)
- [研究の入口｜ビッグテーマと読み方](index.md)
- [Big Theme Radar｜いま追う5候補テーマの比較・順位・観測条件](research/big-themes.md)
- [MISSION｜ASIへの賭けと次の大テーマを定義する目的・不変条件・完成基準](MISSION.md)

## いま追っている大きな変化

出発点のレンズは Situational Awareness LP Letter 5（2026-11-24）の5つの転換（照合済みの要約は [BIBLES](BIBLES.md)）。中心地平は AGI の先の ASI であり、原典はゴールではなく出発点として、原典の外のテーマも見つける。ASI へのハードベットは [構造化ページ](generated/asi-hard-bet.md) でクレーム・証拠状態・反証条件・テーマ接続に分解し、方向仮説・未検証のまま各テーマの一次観測で検証する。

1. **AIがAI研究開発を自動化する Loop 1 RSI**：2027年にアルゴリズム進歩が約1.5 OOM/年、合計約2.0 OOM/年（「1年で3年分」、範囲2〜6年）へ加速し、計算量は事後学習・RL・推論へ移る（4Q26でラボ計算量の約87%）。
2. **物理RSIと「ロボットはソフトウェア問題」**：2028年以降、チップ設計・ロボット建屋へ波及する。ロボティクスはハードではなく汎用物理知能の問題であり、任意のハードへモデルを載せられれば数億〜数十億台のロボット建屋が始まる。
3. **ボトルネック連鎖と供給曲線上の代替**：HBM/DRAM不足→NAND/HBF・光スケールアップ接続、ガスタービン3年超の固定価格受注→燃料電池、固定長期契約→変動価格スポット計算量 `$/kWh`。
4. **フロンティア更新と陳腐化**：直近6か月のモデルが売上の8割超を生むラボ層は「航空会社ではなくジェットエンジン」。ASIは知的財産・人的資本・経営能力・物理資本の4柱を陳腐化させ、実質割引率を押し上げる。
5. **ペーシングと全面停止の非対称性**：安全ペーシング約2倍減速、全面停止テール約10%。市場は「0.3x–0.6x年」の弱気を織り込むと Letter 5 は述べる。

## いまの有力候補（2026-11-24 時点）

| 順位 | テーマ | 一行の見立て | 次の確認観測 | 読む |
| --- | --- | --- | --- | --- |
| 1 | ロボットのかしこさ（Physical AI） | 賭けるのは、AIが賢くなるほど足りなくなる「次の1台を利益が出る状態で動かす機能」。「データ」より先に、昨日までと違う現場・棚配置・機体・新人オペレーターで止まったとき、人を呼ばずに仕事へ戻せるかを見る。見る数字はベンチマーク点数ではなく稼働1,000時間あたりの人の介入時間。解けても標準機能・OEM同梱・オープン化が無料で配れば売り手に残らない。現時点の一次証拠は Symbotic の導入量・契約条件まで。 | 異なる現場・機体・新人での稼働1,000時間あたりの介入時間、同一モデルの複数顧客・複数ハードへの転移、無料配布・抱き合わせ耐性、拠点別工数と受入後現金 | [旗艦ブリーフ](research/themes/robot-intelligence.md) |
| 2 | AI研究開発の自動化（Loop 1 RSI） | フロンティア層は6か月先行の課金を取る「ジェットエンジン」だが陳腐化も速い。上場市場での発現は推論計算・メモリ・電力の供給網に寄り、テーマ3・4と重なる。 | モデル世代別売上、ラボ内利用比率、RL/推論シェア、`$/kWh`、独立ベンチマーク | [テーマブリーフ](research/themes/ai-rd-automation.md) |
| 3 | メモリ・推論計算の詰まり | RL・長時間推論がメモリ帯域・容量を押し上げ、認定済み能力の増産が追いつくまで単価と現金がメモリ側に残るかが焦点。固定価格・上限付き契約は上振れを顧客に返す。既存比較は入力欠損のため次の一次資料で判定する。 | 契約単価と価格上限の割合、認定能力・増産、投資後セグメント現金、スポット `$/kWh`、代替（NAND/HBF・光）採用 | [テーマブリーフ](research/themes/memory-and-inference-compute.md) |
| 4 | 電力・供給曲線の代替 | 10GW〜100GW級クラスターの電力需要が変圧器・ガスタービンの納期を詰まらせ、長期固定価格で売り切ったタービンの上振れを、増産可能な燃料電池などへ移す。 | タービン受注残と契約価格条件、燃料電池の受注MW・単価・稼働率、変圧器リードタイム、データセンターの電力契約 | [テーマブリーフ](research/themes/power-and-substitution.md) |
| 5 | ASIによる陳腐化と新しい希少性（探索） | ASIが知的財産・人的資本・経営能力・物理資本を陳腐化させ、利益は計算・メモリ・電力の制約と、検証済み/実世界データ・設計IP・制度・信頼など新しい希少性へ移る。直接の一次証拠は未確認。 | 陳腐化4柱の直接証拠（減損・優位期間短縮・実質割引率上昇）、新しい希少性への単価・粗利率・契約・投資後現金 | [テーマブリーフ](research/themes/asi-obsolescence-and-new-scarcity.md) |

順位は「テーマの大きさ × 波及経路の太さ × いまの一次証拠の強さ × まだ市場の織り込みが確定していないか」による**調査優先度**であり、投資確信度ではない。状態はテーマ1が「本命」、テーマ2〜4が「有力」、テーマ5が「探索」であり、**ここに示すのはテーマの順位と本命候補であって買いリストではない。個別企業はテーマ確認後に9軸で検証する。** 5テーマは ASI への賭けに照らした現在の候補であり、天井ではない。新しいテーマは同じ手順で追加・再順位する（順位・件数はコードやlintに固定しない）。テーマ5は原典の主張と推論が中心で直接の一次証拠がないため状態を「探索」とし、確認済み・支持・買いとして扱わない。原典の外の次テーマの受け入れ口は [テーマブリーフのテンプレート](templates/theme-brief.md) と [テーマ契約](contract.md#原典の外の次テーマの受け入れ) にある。順位・証拠状態・未確認の観測を構造化したビューは [構造化テーマレーダー](generated/theme-radar.md) にある。

## このリポジトリが示す投資仮説の形と止まる場所

本リポジトリは、次の5点で投資仮説を明示する。(a) **足りなくなる機能**：次の1単位を利益が出る状態で動かす機能（例：ロボット1台なら、止まったときに人を呼ばず仕事へ戻す機能）。(b) **誰が何を測って払うか**：ベンチマーク点数ではなく顧客の成果指標（例：稼働1,000時間あたりの人の介入時間、停止時間/台、$/kWh、投資後現金、粗利率・更新単価）。(c) **誰がタダで配れるか**：標準機能・OEM同梱・オープンウェイト・クラウド抱き合わせ・固定価格/規制で無料配布できる側と、無料配布を免れる堀（顧客チャネル・稼働fleet・現場データ・安全認証・供給制約）。(d) **候補の層・役割と見る証拠**：受益・支払う側・代替・コモディティ化のどこに価値が残るか、次の一次資料と観測条件。(e) **反証条件**：何が出たら撤回・縮小するか。

ここまでがテーマ層の出力である。銘柄の推奨、資産配分、ポジションサイズ、レバレッジ、売買執行は扱わない。具体的な企業名・価格・優位の判定は、テーマ確認後に9軸の入力・一次開示・反転条件が揃った補助層でだけ示す。

## このリポジトリの使い方

1. まず [ASIへのハードベット（構造化）](generated/asi-hard-bet.md) で方向仮説・クレームの証拠状態・反証条件を確認し、[index.md](index.md) か [research/big-themes.md](research/big-themes.md) で追っている大きな変化と5候補テーマの順位を見る。構造化された比較は [generated/theme-radar.md](generated/theme-radar.md)、各テーマのスタック別利益移動・無料配布と残る堀・観測・反証条件は [generated/index.md](generated/index.md) から辿る。
2. 気になるテーマのブリーフを読む：**大きな変化 → 因果メカニズム → 利益の移動（誰が受け取り、誰が払い、何が代替・コモディティ化するか）→ 無料配布と価値捕捉（次の1単位を動かす機能・顧客が払う成果指標・解いても誰がタダで配れるか・残る堀）→ 確認／反証の観測条件 → 既知・織り込み済み・未確認 → 次の一次資料**。対応する構造化ページは `generated/theme-<theme_id>.md`。
3. 必要なだけ企業検証の補助層へ降りる：個別企業の証拠と反証条件は [Letter 5の判断構造と原典外への適用](research/cash-before-obsolescence.md)（[章ごとの索引](research/cash-before-obsolescence.md#letter-5の判断を章ごとにたどる)、SK hynix / NVIDIA、Symbotic 転用）、[HBM・電力・スポット計算量の供給制約整理](research/hbm-and-power-bottlenecks.md)、[構造化知識](generated/index.md) の補助層（因果仮説・制約ノード・適用例）に降りる。
4. 更新し、別のテーマへ広げる：判断を更新するときは情報カットオフ（排他的）より前の証拠だけを使い、確認済み・欠損・次の資料・判定が動く条件をセットで残す。同じ事実がなければ順位・状態・生成物を変えない。同じ手順と構造を別産業のテーマにも使い、原典の外の次テーマは [テンプレート](templates/theme-brief.md) と [受け入れ手順](contract.md#原典の外の次テーマの受け入れ) でコード変更なしに追加する。

## ファイル地図

| 場所 | 内容 |
| --- | --- |
| [research/asi-hard-bet.md](research/asi-hard-bet.md) | ASIへのハードベット研究ノート：方向仮説・クレームの証拠状態・確認/反証の観測条件・テーマ接続 |
| [research/big-themes.md](research/big-themes.md) | Big Theme Radar。現在の5候補テーマの比較・順位・再順位条件・観測カレンダー・原典外テーマの受け入れ |
| [research/themes/robot-intelligence.md](research/themes/robot-intelligence.md) | 旗艦テーマブリーフ：ロボットのかしこさ（Physical AI）。次の1台を利益が出る状態で動かす機能（稼働1,000時間あたりの人の介入時間）と無料配布・残る堀 |
| [research/themes/ai-rd-automation.md](research/themes/ai-rd-automation.md) | AI研究開発の自動化（Loop 1 RSI） |
| [research/themes/memory-and-inference-compute.md](research/themes/memory-and-inference-compute.md) | メモリ・推論計算の詰まり |
| [research/themes/power-and-substitution.md](research/themes/power-and-substitution.md) | 電力・供給曲線の代替 |
| [research/themes/asi-obsolescence-and-new-scarcity.md](research/themes/asi-obsolescence-and-new-scarcity.md) | ASIによる陳腐化と新しい希少性（テーマ5・探索） |
| [templates/theme-brief.md](templates/theme-brief.md) | 原典の外の次テーマを受け入れるためのOKFブリーフ雛形とseeds追加チェックリスト（コード変更不要） |
| [research/cash-before-obsolescence.md](research/cash-before-obsolescence.md) | Letter 5の章別判断索引、SK hynix / NVIDIA の比較、Symbotic への適用 |
| [research/hbm-and-power-bottlenecks.md](research/hbm-and-power-bottlenecks.md) | HBM・電力・スポット計算量の制約整理 |
| [generated/asi-hard-bet.md](generated/asi-hard-bet.md) | ASIへのハードベットの構造化ページ：クレーム・証拠状態・反証条件・テーマ接続（`seeds/asi_bet*.csv` と `theme_bet_links.csv` から生成） |
| [generated/index.md](generated/index.md) | ASIへのハードベット → テーマ（主層） → 原典外の次テーマ受け入れ口 → 仮説・制約ノード・適用例（補助層）の入口（`seeds/` から生成） |
| [generated/theme-radar.md](generated/theme-radar.md) | 構造化テーマレーダー：5テーマの順位・状態・証拠状態・未確認観測・ギャップ（`seeds/themes.csv` 他から生成） |
| `generated/theme-<theme_id>.md` | 各テーマの構造化ページ（無料配布・価値捕捉、スタック別利益移動、観測条件、反証条件、ASIへのハードベット接続、補助層へのリンク、例：[ロボット](generated/theme-robot-intelligence.md)） |
| `seeds/theme_distribution.csv` | 各テーマの次の1単位を利益が出る状態で動かす機能、顧客が払う成果指標、無料配布の担い手/経路、残る堀、証拠状態、次の一次資料 |
| [BIBLES.md](BIBLES.md) / [MISSION.md](MISSION.md) / [contract.md](contract.md) | 出発点の原典、ASIへの賭けと次の大テーマを定義する目的・不変条件・完成基準、テーマ契約・ASIハードベット層契約・原典外テーマ受け入れ・9軸補助契約 |

## 仕組み・再現（詳細）

- 確認は1コマンド：`mise run check`（Lean・出典/テーマlint・生成差分・リポジトリ内CSVを使うdbt/DuckDBビルド）。公開チェックは外部の財務DBやAPIキーを使わない。
- 構造化知識の正本は `seeds/`。ASIへのハードベット層は `asi_bet.csv` / `asi_bet_claims.csv` / `asi_bet_falsifiers.csv` / `theme_bet_links.csv`、テーマ主層は `themes.csv` / `theme_distribution.csv` / `theme_stack_roles.csv` / `theme_observables.csv` / `theme_falsifiers.csv` / `theme_knowledge_links.csv`、補助層は仮説・制約ノード・適用例・企業valuation。追記・修正は `seeds/` に行い、`mise run render` で [generated/](generated/index.md) を再生成する（生成物は手編集しない）。人が書くテーマ・解釈・反証は `research/` に置き、[OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) に従う。dbtは `asi_bet_readiness` / `asi_bet_claim_status` で賭けのクレーム証拠状態・反証条件・「直接の一次証拠なしに確認済みへ上げない」「到来日・確率を捏造しない」「賭けからテーマ順位を自動決定しない」を、`theme_radar` / `theme_readiness` / `theme_stack_capture` / `theme_observable_status` でテーマの順位・証拠状態・未確認の明示・参照整合・一次証拠なしの確認済み禁止・`theme_distribution` の全テーマ完全性（次の1単位を動かす機能・顧客が払う成果指標・無料配布の担い手/経路・残る堀）を検証する。
- 検索・参照は `mise run ctx -- map`、`mise run ctx -- find 'テーマ' --limit 3`、`mise run ctx -- open research/big-themes.md#結論-いま追う5テーマと順位 --budget 8000` など、Gitから再生成するDuckDB索引を使う。過去検索は `--ref` と `--as-of` を併用する。
- テーマの定量・検証モデルは [models/marts/theme_radar.sql](models/marts/theme_radar.sql) と [theme_readiness.sql](models/marts/theme_readiness.sql)、ASIハードベット層は [asi_bet_readiness.sql](models/marts/asi_bet_readiness.sql) と [asi_bet_claim_status.sql](models/marts/asi_bet_claim_status.sql)。個別企業の補助モデルは [models/marts/valuation_gap.sql](models/marts/valuation_gap.sql)（評価余裕）と [relative_decision.sql](models/marts/relative_decision.sql) / [regime_robustness.sql](models/marts/regime_robustness.sql)（相対判定）。価格逆算の条件は [procedures/market-implied-cash.md](procedures/market-implied-cash.md)。半導体の共通事実の正本は[既存のデータ基盤](https://github.com/KAFKA2306/semiconductor-earnings-model/blob/main/docs/data-sources.md)のまま。
- 初版の完成基準は [MISSION](MISSION.md#初版の完成基準)。原典再現・反証・移植の既存トラック：[原典再現 #5](https://github.com/KAFKA2306/aschenbrenner/issues/5) · [反証と異常系 #6](https://github.com/KAFKA2306/aschenbrenner/issues/6) · [未論及企業への移植 #7](https://github.com/KAFKA2306/aschenbrenner/issues/7)。MISSIONの完成基準に沿う追跡：[ASIへのハードベットの観測・反証ループ #8](https://github.com/KAFKA2306/aschenbrenner/issues/8) · [旗艦テーマ「ロボットのかしこさ」の一次資料検証 #9](https://github.com/KAFKA2306/aschenbrenner/issues/9) · [原典外の次テーマの発見・追加 #10](https://github.com/KAFKA2306/aschenbrenner/issues/10)

公開資料を使う非公式の独立研究です。レオポルド・アッシェンブレナー本人および Situational Awareness LP との関係はありません。

## 半導体の設備取得契約を照合する

```sh
mise run semiconductor-check --as-of 2026-11-15
```

semiconductor-earnings-model の公開 Gold API を直接読み、dbt で Micron と SK hynix の連結有形固定資産取得契約残高を会社内で前四半期と比較する。JSON に情報締切、API スキーマ版、入力 SHA-256、両四半期の事実 ID・公表日・出典箇所を返す。保存済みの同じ Gold API 応答を `--snapshot /path/to/gold.json` で指定すると、ネットワークなしでその入力を再計算できる。通常実行は CLI と SQL のみで、モデル呼び出しはない。

締切当日までに公表された観測だけを使う。欠測、競合、定義や単位の差は比較ステータスに残す。取得契約はメモリ供給を検証するための先行指標で、HBM 能力、稼働済み設備、現金投資や利益は別途観測する。旗艦のロボット仮説には、同じ API にない拠点別導入工数・介入時間・受入後現金が必要となる。

## 上流の欠測データをIssueとして起票する

```sh
mise run upstream-issues
```

`seeds/upstream_data_gaps.csv` に、気になるが上流の公開データにない観測（テーマID・観測ID・欠けている観測・なぜ要るか・いま観測できていること・期待する出力・完了条件・欠測確認日・根拠URL）を1行1件で登録する。登録は特定テーマの細部に偏らず、テーマの大きさ・順位に照らして判定を動かす観測を優先し、複数テーマにまたがるようにする。通常実行はドライランで、`themes.csv` のテーマ順位順（順位はコードに固定しない）に並べ、`templates/upstream-data-gap.md` からIssue本文を決定的にレンダリングする。`gh` もネットワークも呼ばず、LLM呼び出しもない。本文は `--gap <gap_id>` で確認でき、`--json` でテーマ順位・状態つきの全件を機械可読に出力する。

```sh
mise run upstream-issues -- --apply
```

`--apply` で `upstream_repo` のIssueを `gh issue create` で起票する。各本文の先頭には `<!-- aschenbrenner-upstream-gap: <gap_id> -->` の隠しマーカーを置き、既存のopen/closed Issueに同じマーカーがあれば重複起票せずスキップする。`--sync-existing` を付けた場合だけ、既存open Issueの本文がテンプレート出力と違うときに更新する（closedは触らない）。`mise run check` は、CSVのテーマ・観測参照をdbtテストで、レンダリング・重複判定・作成引数・テーマ順位順の並びをオフラインのユニットテストで検証する。

上流で解くべきデータ取得・実装はここでは行わない。欠測を上流のデータ契約に沿った依頼として渡し、`missing` と `not_disclosed`、一次開示の範囲、既存取得経路の利用を完了条件に含めることがこの仕組みの役割である。
