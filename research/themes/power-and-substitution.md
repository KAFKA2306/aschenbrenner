---
type: ThesisReview
id: power-and-substitution
title: "電力・供給曲線の代替：変圧器・ガスタービンの詰まりから燃料電池・変動価格へ"
description: "AIクラスターの電力需要が変圧器・ガスタービンの納期を詰まらせ、固定価格の上振れを増産可能な代替電源と変動価格へ移す経路を整理する。"
status: draft
x-aschenbrenner-cutoff-date: "2026-11-24"
sources:
  - id: source-1
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf"
    title: "Situational Awareness LP Letter 5 (Q3 2026)"
  - id: source-2
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2024-06-06"
    resource: "https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf#page=75"
    title: "Situational Awareness (2024) IIIa: Racing to the Trillion-Dollar Cluster (pp. 3, 75–88)"
  - id: source-3
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-17"
    resource: "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"
    title: "NVIDIA Q3 FY27 Financial Results (background only)"
  - id: source-4
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-04-06"
    resource: "https://www.anthropic.com/news/google-broadcom-partnership-compute"
    title: "Anthropic and Google/Broadcom compute partnership (compute buildout background)"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-05-06"
    resource: "https://www.anthropic.com/news/higher-limits-spacex"
    title: "Anthropic higher limits with SpaceX compute (compute buildout background)"
---

# 電力・供給曲線の代替

**結論（2026-11-24 時点）：調査優先度は4位。** 変化は巨大で、Letter 5 と2024年原典のボトルネック連鎖も明確だが、**リポジトリ内に電力・重電・燃料電池企業の一次開示証拠が存在しない**。現時点で確認できるのは原典の主張と、AI計算需要の間接証拠（NVIDIAの全社決算、Anthropicの計算調達）だけであり、テーマ状態は「有力」、個別企業はテーマ確認後に9軸で検証する（ここは買いリストではない）。裏を返せば証拠の空白が最も大きく、一次資料を当てたときの情報価値は大きい。

判断時点は 2026-11-24、一次証拠は 2026-11-23 までに公表されたものに限る。

**共通の問い（次の1単位を利益が出る状態で動かす機能と無料配布）**：このテーマの「次の1単位」は次の大規模クラスター・発電設備を利益が出る状態で動かすことにある。顧客が払うのは受注MW・稼働率・リードタイム・電力契約$/kWhの改善である。固定価格・規制料金・長期供給契約・既存大手の垂直統合・標準的な系統接続ルールが上振れを顧客へ配れば、設備売り手には残らない（本リポジトリの推論。無料配布・価値捕捉の一次証拠は未確認）。

**ASIへのハードベットとの接続**：このテーマは [ASIへのハードベット](../asi-hard-bet.md) のクレーム `new-scarcity-migration`（新しい希少性・制約への利益移動）と `ai-infrastructure-demand`（AI計算・メモリ・電力インフラの需要と投資の拡大）に接続する。研究の流れ（拾う → テーマ化 → 反証可能 → 順位 → 企業で検証 → 更新）では、原典の電力ボトルネック連鎖を観測条件へ分解し、リポジトリ内の一次証拠が空白のため、次の開示を一次資料として当てて観測条件を埋める位置にある。テーマの順位は賭けから自動決定せず、`seeds/themes.csv` の調査優先度と本ブリーフの一次証拠で決める。構造化ビューは [generated/theme-power-and-substitution.md](../../generated/theme-power-and-substitution.md)、賭けの構造化は [generated/asi-hard-bet.md](../../generated/asi-hard-bet.md)。

## 1. 何が変わるのか

- **電力が上流の物理上限になる**：10GW〜100GW級クラスターへの競争で、送配電網と高圧変圧器がボトルネックになり得る（2024年原典 IIIa, pp. 3, 75–88）[^source-2]。既存研究 [HBM・電力・スポット計算量の供給制約整理](../hbm-and-power-bottlenecks.md) は、変圧器を `transformer-capacity` の制約ノードとして整理する。
- **ガスタービンの固定価格販売が上振れを止める**：ガスタービンは受注残が3年以上埋まっても長期固定価格で枠を売り切ると、後続の値上がり益を取り込めない（Letter 5 Appendix A, pp. 149–156）[^source-1]。既存の [lead-time-bottleneck](../../generated/lead-time-bottleneck.md) が扱う「増産の遅れと価格決定力」の典型例。
- **供給曲線上の代替（燃料電池）**：電力不足と価格上昇が進むほど、半導体型に増産できる燃料電池などが供給曲線上で採算圏に入る（Letter 5 Appendix A, pp. 149–156）[^source-1]。既存の [power-generation-capacity](../../generated/power-generation-capacity.md) と [supply-curve-substitution](../../generated/supply-curve-substitution.md) に対応。
- **固定長期契約から変動価格へ**：RSIにより推論1kWh当たりの価値が上がる局面では、長期固定契約で枠を縛られた設備より短期・変動価格の計算能力に超過回収が集中し得る（Letter 5 IIc, pp. 98–105）[^source-1]。既存の [spot-compute-capacity](../../generated/spot-compute-capacity.md)。
- **AI計算需要の広がり（間接証拠）**：Anthropic は TPU 追加調達[^source-4]と SpaceX からの計算力確保[^source-5]を発表し、NVIDIA Q3 FY27 は売上1,158億ドル（前年同期比103%増）・GAAP粗利率74.8%・営業CF−設備投資438.31億ドル[^source-3]。ただしこれらはクラスター電力需要・タービン需給・変圧器リードタイムの直接証拠ではない。既存整理も NVIDIA の全社決算を物理原単位の証拠にしないと定めている。

## 2. 因果メカニズムと利益の移動

| 役割 | 誰・何が該当するか | 根拠と状態 |
| --- | --- | --- |
| **受益：変圧器・送配電設備** | 高圧変圧器・送配電網設備の製造・増産。 | 2024年原典と既存研究の制約ノード [transformer-capacity](../../generated/transformer-capacity.md)。受注残・価格・リードタイムの一次証拠は未確認。契約が固定価格なら上振れは顧客へ流れる。 |
| **受益：ガスタービン（量は取れるが上振れは制限）** | 受注残3年以上のガスタービン事業者。 | Letter 5 Appendix A, pp. 149–156[^source-1]：長期固定価格で売り切ると上振れ露出が消える。数量は受益でも価格上振れの取り込みは契約次第。 |
| **受益：代替電源（燃料電池など）** | 半導体型に増産でき、供給曲線上で採算圏に入る代替。 | Letter 5 Appendix A, pp. 149–156[^source-1]。コスト・効率・稼働率・燃料調達の一次証拠は未確認。 |
| **受益：firm な電力・系統接続を握る事業者** | 系統接続済み電力、変動価格販売の事業者。 | 本リポジトリの推論。規制料金・契約形態で取り分が変わる。一次証拠は未確認。 |
| **支払う側：データセンター開発者・クラウド・大口買い手** | 電力・変圧器・タービン・計算容量を購入する側。 | Letter 5 の固定長期契約 vs 変動価格の整理（IIc）[^source-1]と既存の [entity_constraints](../../seeds/entity_constraints.csv)。 |
| **代替・コモディティ化** | 固定長期価格で売り切られたガスタービン枠の上振れ、納期遅れの従来電源。 | Letter 5 の主張と本リポジトリの推論。 |

**利益移動の要点（本リポジトリの推論）**：ボトルネックが「モノ（変圧器・タービン）」にある間は設備メーカーが数量・価格で受益しやすいが、長期固定価格契約は上振れを買い手に残す。ボトルネックが長期化して価格が上がるほど、増産速度の速い代替電源へ需要と価格改定余地が移る。最終的な支払いはデータセンター開発者・クラウド・電力利用者に寄り、規制・固定価格の下では設備側に超過現金が残らない可能性がある。

## 3. 成立条件と先行観測

| 観測 | 支持条件 | 反証・逆転条件 | 一次資料・時期 |
| --- | --- | --- | --- |
| ガスタービン受注残と契約価格 | 受注残が長期化し、変動・エスカレーション条項のある契約が増える | 増産で納期が早期に解消する、または固定価格契約で上振れが取れない | ガスタービン・発電設備企業の10-K/四半期開示（受注残、契約条件、価格）。次回以降の開示 |
| 燃料電池など代替の受注・経済性 | 受注MW・単価・稼働率・効率・燃料調達が確認でき、顧客採用が広がる | コスト・信頼性・燃料供給・メンテナンスで失格し、採用が実証止まり | 燃料電池・代替電源企業の10-K/四半期開示。次回以降の開示 |
| 変圧器・系統制約 | 高圧変圧器のリードタイム長期化、価格上昇、増産投資 | 増産でリードタイムが短期化、または系統接続が早期に緩む | 変圧器・送配電企業の開示、系統運用者の接続待ちデータ。次回以降の開示 |
| 電力契約 $ /kWh | データセンターの電力契約が固定から変動・高単価へ移り、曖昧な上振れが代替電源・変動販売側へ移る | AI設備投資が減速・停止し、電力需要が一巡する | データセンター・クラウド・電力会社の契約開示、規制文書。次回以降の開示 |
| AI計算需要 | 計算契約・設備投資が継続し、10GW〜100GW級クラスターの建設が進む | 安全ペーシング（約2倍減速）・全面停止（テール約10%）・規制・需要一巡で設備投資が止まる | 2024年原典の予測[^source-2]、Letter 5 Id–Ie[^source-1]、NVIDIA・Anthropic等の開示（間接証拠）。継続観測 |

**判断を動かす条件**：テーマを「確認済み」へ上げるには、電力・重電・燃料電池企業の一次開示で、受注残・契約価格条件・代替の受注MW・単価・稼働率・変圧器リードタイムの少なくとも2つが確認でき、価格・現金が供給側に残る証拠が揃うこと。AI設備投資の減速、燃料電池の失格、固定価格・規制による上振れ遮断、AI効率化による計算量当たり電力の低下が観測されれば順位を下げる。

## 4. 既知・織り込み・未確認

- **確認済み一次事実**：NVIDIA Q3 FY27 の全社業績[^source-3]、Anthropic の TPU 追加調達・SpaceX 計算力確保[^source-4][^source-5]。いずれも電力・重電の直接証拠ではない。
- **Letter 5・2024年原典の主張**：10GW〜100GW級クラスター、変圧器・ガスタービンのボトルネック、固定価格タービンの上振れ遮断、燃料電池への供給曲線代替、変動価格 $ /kWh への価値移動[^source-1][^source-2]。
- **既存リポジトリの状態**：`constraint_node_economics.csv` の変圧器・発電代替・スポット計算量の物理原単位、認定能力、増産量、リードタイムは 2026-11-23 時点で未充填（`unobservable`）。`seeds` の価格・原単位を推測値で埋めていない。
- **市場の織り込み**：未確認。本リポジトリで電力・重電企業の日付付き価格比較は行っていない。
- **未確認**：タービン受注残と契約価格条件、燃料電池の受注・単価・効率・稼働率・燃料調達、変圧器のリードタイム・増産、実際のクラスター電力需要、系統接続・規制料金、データセンターの電力契約 $ /kWh、代替への需要移動、AI設備投資の持続。

## 5. 次の一次資料

1. ガスタービン・発電設備企業の10-K/四半期開示：受注残、契約価格条件（固定・変動・エスカレーション）、納期、増産投資。
2. 燃料電池・代替電源企業の10-K/四半期開示：受注MW、単価、効率、稼働率、燃料調達、顧客。
3. 高圧変圧器・送配電設備企業の開示：リードタイム、受注、増産能力、価格。
4. 系統運用者・規制当局（FERC/州公益事業委員会等）の系統接続待ち・料金・設備投資文書。
5. EIA/IEA等の公式エネルギー統計。
6. データセンター・ハイパースケーラーの電力購入契約・設備投資・電力開示。
7. AI需要側：Anthropic等の計算契約、NVIDIA等の決算（間接証拠として扱う）。

## 関連ノート

- [Big Theme Radar](../big-themes.md)
- [ASIへのハードベット](../asi-hard-bet.md)
- [ロボットのかしこさ](robot-intelligence.md) · [AI研究開発の自動化](ai-rd-automation.md) · [メモリ・推論計算の詰まり](memory-and-inference-compute.md) · [ASIによる陳腐化と新しい希少性](asi-obsolescence-and-new-scarcity.md)
- [HBM・電力・スポット計算量の供給制約整理](../hbm-and-power-bottlenecks.md)
- [Letter 5の判断構造と原典外への適用](../cash-before-obsolescence.md)
- [構造化テーマビュー（生成）](../../generated/theme-power-and-substitution.md) · [構造化テーマレーダー](../../generated/theme-radar.md)
- [transformer-capacity](../../generated/transformer-capacity.md) · [power-generation-capacity](../../generated/power-generation-capacity.md) · [spot-compute-capacity](../../generated/spot-compute-capacity.md) · [supply-curve-substitution](../../generated/supply-curve-substitution.md)
- [MISSION](../../MISSION.md) · [BIBLES](../../BIBLES.md) · [テーマ契約と9軸の補助契約](../../contract.md)

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf
[^source-2]: https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf#page=75
[^source-3]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
[^source-4]: https://www.anthropic.com/news/google-broadcom-partnership-compute
[^source-5]: https://www.anthropic.com/news/higher-limits-spacex
