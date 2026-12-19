---
type: ThesisReview
id: memory-and-inference-compute
title: "メモリ・推論計算の詰まり：HBM不足からNAND/HBF・光接続・スポット $/kWh へ"
description: "RL・長時間推論への計算量シフトがメモリとスポット計算の供給制約をどう価格・契約・代替へ移すかを、既存研究と一次開示から整理する。"
status: draft
x-aschenbrenner-cutoff-date: "2026-11-24"
sources:
  - id: source-1
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf"
    title: "Situational Awareness LP Letter 5 (Q3 2026)"
  - id: source-2
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "SK hynix Q3 2026 Business Results"
  - id: source-3
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-16"
    resource: "https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm"
    title: "SK hynix Form 6-K (2026-11-16)"
  - id: source-4
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-17"
    resource: "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"
    title: "NVIDIA Q3 FY27 Financial Results"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-04-06"
    resource: "https://www.anthropic.com/news/google-broadcom-partnership-compute"
    title: "Anthropic and Google/Broadcom compute partnership"
  - id: source-6
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-05-06"
    resource: "https://www.anthropic.com/news/higher-limits-spacex"
    title: "Anthropic higher limits with SpaceX compute"
---

# メモリ・推論計算の詰まり

**結論（2026-11-24 時点）：テーマ状態は「有力」、調査優先度は3位。** 変化は明確で一次証拠も最も揃っているが、テーマとしての発見はかなり済んでおり、既存の [Letter 5の判断構造と原典外への適用](../cash-before-obsolescence.md) は比較日時点の株式数・為替・事業基準価値・製品別契約条件が揃わないため `needs_evidence`。残る仕事は「テーマを当てる」ことより「価格上限の割合、製品別の投資後現金、株式数・為替を埋めて価格と突き合わせる」ことにある。利益がメモリメーカーに残るか、アクセラレータベンダー・顧客に返るか、NAND/HBF・光接続へ移るかが焦点。個別企業はテーマ確認後に9軸で検証する（ここは買いリストではない）。

判断時点は 2026-11-24、一次証拠は 2026-11-23 までに公表されたものに限る。

**共通の問い（次の1単位を利益が出る状態で動かす機能と無料配布）**：このテーマの「次の1単位」は次の計算クラスターを利益が出る状態で動かすことにある。顧客が払うのは契約単価・$/kWh・供給リードタイム・投資後セグメント現金の改善である。固定価格・上限付き契約、代替技術（NAND/HBF・光接続）、垂直統合・内製が値上がり分を顧客へ流せば、機能が解けてもメモリ売り手の粗利・投資後現金は残らない（本リポジトリの推論。無料配布・価値捕捉の一次証拠は未確認）。

**ASIへのハードベットとの接続**：このテーマは [ASIへのハードベット](../asi-hard-bet.md) のクレーム `new-scarcity-migration`（新しい希少性・制約への利益移動）と `ai-infrastructure-demand`（AI計算・メモリ・電力インフラの需要と投資の拡大）に接続する。研究の流れ（拾う → テーマ化 → 反証可能 → 順位 → 企業で検証 → 更新）では、メモリ・推論計算のボトルネックをテーマとして定義し、一次証拠が最も揃う反面、既存比較の不足入力を一次開示で埋めて企業検証へ進む段階にある。テーマの順位は賭けから自動決定せず、`seeds/themes.csv` の調査優先度と本ブリーフの一次証拠で決める。構造化ビューは [generated/theme-memory-and-inference-compute.md](../../generated/theme-memory-and-inference-compute.md)、賭けの構造化は [generated/asi-hard-bet.md](../../generated/asi-hard-bet.md)。

## 1. 何が変わるのか

- **計算量シフト**：強化学習と長時間エージェント推論がフロンティアラボ計算量の約87%（4Q26、事前学習13%）を占める。メモリ帯域・容量の原単位が急増する（Letter 5 IIb, pp. 86–97; IIb Fig. 47, p. 89）[^source-1]。
- **増産のラグ**：認定済み能力の増産にはファブ建設・顧客認定のラグがある。需要が供給を上回ると単価が上がり、増産投資を誘発する（Letter 5 IIb, pp. 86–97）[^source-1]。
- **供給曲線上の代替**：DRAM不足が深刻化すると、KVキャッシュ退避向けのNAND/HBFや光スケールアップ接続など、平時は性能・コストで劣る代替が供給曲線上で採算圏に入る（Letter 5 IIb, pp. 86–97）[^source-1]。
- **固定契約から変動価格へ**：RSIにより推論1kWh当たりの価値が上がる局面では、長期固定契約で枠を縛られた設備より短期・変動価格の計算能力に超過回収が集中し得る。需要急減時は変動価格側が最初に削減される（Letter 5 IIc, pp. 98–105）[^source-1]。

## 2. 因果メカニズムと利益の移動

| 役割 | 誰・何が該当するか | 根拠と状態 |
| --- | --- | --- |
| **受益：メモリメーカー** | 価格転嫁できるメモリメーカー。 | SK hynix Q3 2026 営業利益83.3338兆ウォン。2027〜2028年生産能力の過半に相当する長期契約を確保し、合意価格範囲内で市況を反映する仕組みを開示[^source-2]。ただし価格上限付き契約の割合は未開示で、既存整理の捕獲率（`capture_share`）は未確認（[制約整理](../hbm-and-power-bottlenecks.md)）。 |
| **受益：変動価格の計算能力** | 短期・変動価格で計算を売る事業者。 | Letter 5 の主張（IIc, pp. 98–105）[^source-1]。具体的な $/kWh・粗利率の一次証拠は本リポジトリにない。 |
| **受益：代替（NAND/HBF・光接続）** | 一次ボトルネックが詰まったときに供給曲線上で採算圏に入る代替。 | Letter 5 の主張（IIb）[^source-1]と既存の [supply-curve-substitution](../../generated/supply-curve-substitution.md)。採用・認定の一次証拠は未確認。 |
| **支払う側：アクセラレータベンダー** | NVIDIA は HBM の支払側（`entity_constraints` で payer）であり、同時にアクセラレータ設計IPの受益側。 | NVIDIA Q3 FY27 全社売上1,158億ドル（前年同期比103%増）、GAAP粗利率74.8%、営業CF 482.53億ドル−設備投資44.22億ドル＝438.31億ドル[^source-4]。全社値でありGPU単体・メモリ原単位の直接証拠ではない。Anthropic は TPU 追加調達[^source-5]と SpaceX からの計算力確保[^source-6]を発表しており、代替採用と NVIDIA 需要増は同時に起こり得る。 |
| **支払う側：固定価格・長期契約の買い手／AI利用者** | 長期固定で容量を押さえた計算の買い手は上振れを手放し、需要急減時は保護される。 | 契約構造の整理（`fixed_price`/`capped_range`/`market_spot`）は [constraint_nodes](../../generated/lead-time-bottleneck.md) と [spot-compute-capacity](../../generated/spot-compute-capacity.md)。個別契約の一次証拠は未確認。 |
| **代替・コモディティ化** | 価格上限・固定価格契約の上振れ、旧世代メモリ、長期固定計算枠の超過収益。 | 既存の [lead-time-bottleneck](../../generated/lead-time-bottleneck.md) と本リポジトリの推論。 |

## 3. 成立条件と先行観測

| 観測 | 支持条件 | 反証・逆転条件 | 一次資料・時期 |
| --- | --- | --- | --- |
| 契約単価と価格上限 | 同一製品区分の契約単価が上昇し、価格上限のない／少ない契約の割合が高い | 値上げ分が価格上限・数量契約で顧客に流れ、メモリメーカーの投資後現金が伸びない | SK hynix・Micron・Samsung の四半期開示、10-Q/6-K、契約条件。次回以降の開示 |
| 認定能力と増産 | 認定済み能力の増産にラグが続き、需要が供給を上回る | 増産・認定・在庫放出が先行し、需給が早期に緩む | 各社の設備投資・ファブ計画・認定能力。次回以降の開示 |
| 投資後セグメント現金 | 製品別営業CFから設備投資・運転資本を引いた現金が改善する | 営業利益・全社CFだけが伸び、製品別・投資後現金が確認できない／悪化する | 各社のセグメント開示・キャッシュフロー計算書。次回以降の開示 |
| スポット $ /kWh | 短期・変動価格の計算単価が上昇し、固定価格との差が開く | 推論効率化・需要一巡で $ /kWh が下落し、変動価格側が最初に削減される | クラウド・GPU rental の価格開示、利用契約。継続観測 |
| 代替の認定・採用 | NAND/HBF・光スケールアップ接続が主要顧客に採用され、一次ボトルネックを緩和する | 代替が品質・歩留まり・認定で失格し、DRAM/HBM の詰まりが続く | メモリ・ネットワーク企業の開示、顧客設計採用。次回以降の開示 |
| 比較入力の充足 | 比較日の自己株式控除後株式数、為替、基準価値、撤退費用、優位上限が揃う | 欠損が続く間は `needs_evidence` | SK hynix 6-K は11月5日の自己株式23,693,272株の消却後、発行済み706,799,093株と報告[^source-3]するが、既存研究は比較日時点の自己株式控除後株式数を依然として不足と整理。KRX・発行体開示 |

**判断を動かす条件（既存研究の反転条件を踏襲）**：メモリの供給不足が手取りに残り（契約単価・投資後現金が改善）、NVIDIA の高粗利率が長続きせず、同じ価格時点・割引率・資本支出の前提で逆算して価格を説明するのに供給逼迫の長期化が必要なとき、メモリ優位を支持できる。需要仮説が正しくても価格に織り込まれていれば優位とは判定しない。増産・認定が先行する、価格上限で上振れが流れる、NVIDIA が ASIC 採用進展後も高実現価格・高粗利率を維持する、需要が一巡する場合は反証・縮小。

## 4. 既知・織り込み・未確認

- **確認済み一次事実**：SK hynix Q3 2026 営業利益83.3338兆ウォン・長期契約の存在・価格範囲の仕組み[^source-2]。SK hynix 6-K の株式数[^source-3]。NVIDIA Q3 FY27 の全社業績[^source-4]。Anthropic の TPU 追加調達・SpaceX 計算力確保[^source-5][^source-6]。
- **Letter 5 の主張**：4Q26で事後学習・RL・推論がラボ計算量の約87%。市場が「0.3x–0.6x年」の弱気を織り込み、メモリ株は2027年予想利益の約1倍、データセンターは既契約価値の約1.0–1.2倍。SK hynix の株価は同ファンドの2027年利益予想の約2倍（期末純資産約1倍）という試算で、直近LTAの一部には価格下限のみで上限がないと述べる[^source-1]。**これらは原典の主張・試算であり、本リポジトリの価格モデルの結論ではない。**
- **既存比較の状態**：`cash-before-obsolescence` は比較日の終値（SK hynix 1,085,000 KRW、NVIDIA 165.05 USD、[comparison_inputs](../../seeds/comparison_inputs.csv)）を置くが、自己株式控除後株式数、 USD/KRW の同一通貨・同一実質割引率への換算、基準価値、製品別契約条件が不足し `needs_evidence`。詳細は [Letter 5の判断構造と原典外への適用](../cash-before-obsolescence.md)。
- **未確認**：価格上限付き契約の割合、製品別実現価格・投資後現金、認定済み能力と増産タイミング、NAND/HBF・光接続の採用、スポット $ /kWh の実勢、需要の持続、市場が織り込む期待。

## 5. 次の一次資料

1. SK hynix・Micron・Samsung の四半期開示、10-Q/6-K、決算説明資料：製品別売上・契約・価格上限・設備投資・在庫。
2. KRX・発行体の比較日時点の自己株式控除後株式数、為替、資本支出。
3. DRAM/HBM の契約価格・スポット価格の一次統計。
4. クラウド・GPUレンタルの $ /kWh と契約形態（固定・変動・上限）。
5. NVIDIA・AMD・顧客の製品別・セグメント開示と ASIC/TPU 採用。
6. NAND/HBF・光スケールアップ接続の認定・採用に関する顧客・サプライヤー開示。
7. 需要側：ハイパースケーラーの設備投資・計算契約（NVIDIA・Anthropic 等）。

## 関連ノート

- [Big Theme Radar](../big-themes.md)
- [ASIへのハードベット](../asi-hard-bet.md)
- [ロボットのかしこさ](robot-intelligence.md) · [AI研究開発の自動化](ai-rd-automation.md) · [電力・供給曲線の代替](power-and-substitution.md) · [ASIによる陳腐化と新しい希少性](asi-obsolescence-and-new-scarcity.md)
- [Letter 5の判断構造と原典外への適用](../cash-before-obsolescence.md)
- [HBM・電力・スポット計算量の供給制約整理](../hbm-and-power-bottlenecks.md)
- [構造化テーマビュー（生成）](../../generated/theme-memory-and-inference-compute.md) · [構造化テーマレーダー](../../generated/theme-radar.md)
- [hbm-capacity](../../generated/hbm-capacity.md) · [spot-compute-capacity](../../generated/spot-compute-capacity.md) · [lead-time-bottleneck](../../generated/lead-time-bottleneck.md) · [supply-curve-substitution](../../generated/supply-curve-substitution.md)
- [MISSION](../../MISSION.md) · [BIBLES](../../BIBLES.md) · [テーマ契約と9軸の補助契約](../../contract.md)

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf
[^source-2]: https://news.skhynix.com/en/q3-2026-business-results/
[^source-3]: https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm
[^source-4]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
[^source-5]: https://www.anthropic.com/news/google-broadcom-partnership-compute
[^source-6]: https://www.anthropic.com/news/higher-limits-spacex
