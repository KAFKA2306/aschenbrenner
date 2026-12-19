---
type: ThesisReview
id: asi-bet-thesis
title: "ASIへのハードベット：AGIは通過点にすぎないという方向仮説と検証条件"
description: "ASIへのハードベットを主張・観測・反証・テーマ接続に分解し、Letter 5の主張・確認済み一次事実・本リポジトリの推論・未確認を分けて読むための研究ノート。"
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
    resource: "https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf"
    title: "Situational Awareness: The Decade Ahead (2024)"
  - id: source-3
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-17"
    resource: "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"
    title: "NVIDIA Q3 FY27 Financial Results"
  - id: source-4
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "SK hynix Q3 2026 Business Results"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-23"
    resource: "https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm"
    title: "Symbotic FY2026 Form 10-K"
  - id: source-6
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-04-06"
    resource: "https://www.anthropic.com/news/google-broadcom-partnership-compute"
    title: "Anthropic and Google/Broadcom compute partnership"
  - id: source-7
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-05-06"
    resource: "https://www.anthropic.com/news/higher-limits-spacex"
    title: "Anthropic higher limits with SpaceX compute"
  - id: source-8
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-16"
    resource: "https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm"
    title: "SK hynix Form 6-K (2026-11-16)"
---

# ASIへのハードベット

**このノートの位置づけ：ASIへのハードベットは検証前の方向仮説であり、確認済み事実ではない。** 判断時点は 2026-11-24（Letter 5 公表日）、一次証拠は 2026-11-23 までに公表されたものに限る。ここでは賭けを「何を主張し、何を観測し、何が起きたら間違いを認めるか」に分解する。構造化されたクレーム・証拠状態・反証条件・テーマ接続は [ASIへのハードベット（生成）](../generated/asi-hard-bet.md) と `seeds/asi_bet*.csv` が正本であり、このノートは人間向けの読み物である。

## 何を賭けるか

**AGIは通過点にすぎない。我々はASI（Artificial Superintelligence）に賭ける。** AGIの達成や既存業務への漸進的なAI導入をゴールに置くと、その先の構造変化——進歩の自己加速、物理世界への波及、価値の陳腐化と新しい希少性への移動——を取り逃す。したがって本リポジトリは、ASIが何を希少にし、利益を誰から誰へ移し、誰が払い、何が代替・コモディティ化するのかを、コンセンサスが固まる前にテーマとして定義しようとする。

原典のアンカーは Letter 5 と 2024年原典である[^source-1][^source-2]。

- **Loop 1 RSI**：Letter 5 は、AIによるR&D自動化で2027年にアルゴリズム進歩が約1.5 OOM/年（物理計算量と合わせ合計約2.0 OOM/年、「1年で3年分」、範囲2〜6年）へ加速し、4Q26にはフロンティアラボ計算量の約87%が事後学習・RL・推論へ移ると主張する（Letter 5 Ia, pp. 10–31; Ib–Ic, pp. 32–53; IIb Fig. 47, p. 89; IIc, p. 101）[^source-1]。
- **物理RSI**：2028年以降、チップ設計・ソフト移植・ロボット建屋へ波及し、ロボティクスはハードではなくソフトウェア（汎用物理知能）の問題になる（Letter 5 Ia; IIc, p. 101; IId, pp. 106–109）[^source-1]。
- **陳腐化と新しい希少性**：ASIは知的財産・人的資本・経営能力・物理資本（ロボット建屋後）を陳腐化させ、高リターン投資が実質割引率を押し上げる。ゆえに陳腐化前の短期現金回収が基準になる（Letter 5 IIa, pp. 71–85; IIe, pp. 110–121）[^source-1]。利益は計算・メモリ・電力のボトルネックと、検証済み/実世界データ・設計IP・制度/信頼など新しい希少性へ移る、というのが本リポジトリの推論である。

**賭けは方向を定めるために強く持ち、証拠の扱いは厳しく保つ。** 到来時期や確率を確認済み事実として扱わず、賭けを理由に未確認を確認済みへ昇格させない。テーマの順位・状態は `seeds/themes.csv` と各テーマの観測・反証条件で決め、この賭けから自動決定しない。

## 主張の分解と証拠状態

| クレーム | 内容 | 証拠状態（2026-11-24 時点） |
| --- | --- | --- |
| `agi-waypoint` | 中心地平はAGIではなくASI。AGI達成・漸進的導入をゴールに置かない。 | 本リポジトリの推論 |
| `loop1-rsi` | AIがAI研究開発を自動化し、進歩が自己加速する。 | 原典の主張（Letter 5） |
| `physical-rsi` | 2028年以降、チップ設計・ロボット建屋の物理RSIへ波及する。 | 原典の主張（Letter 5） |
| `obsolescence-four-pillars` | ASIは知財・人的資本・経営能力・物理資本の4柱を陳腐化させ、実質割引率を押し上げる。 | 原典の主張（Letter 5） |
| `new-scarcity-migration` | 利益は計算・メモリ・電力の制約と新しい希少性へ移る。 | 本リポジトリの推論 |
| `ai-infrastructure-demand` | AI計算・メモリ・電力インフラの需要と投資が拡大している。 | 一部確認済み（一次） |

`ai-infrastructure-demand` の周辺一次証拠は以下のとおりだが、いずれも全社値・調達契約であり、ASI由来の陳腐化や新しい希少性の製品別捕捉を直接確認するものではない。

- NVIDIA Q3 FY27（2026-11-17）：全社売上1,158億ドル（前年同期比103%増）、GAAP粗利率74.8%、営業CF 482.53億ドル−設備投資44.22億ドル＝438.31億ドル[^source-3]。
- SK hynix Q3 2026（2026-10-28）：営業利益83.3338兆ウォン、2027〜2028年生産能力の過半に相当する長期契約、合意価格範囲内で市況を反映する仕組み[^source-4]。
- Anthropic：2026-04-06 にTPU追加調達[^source-6]、2026-05-06 にSpaceXから計算力確保[^source-7]。
- Symbotic FY2026 10-K（2026-11-23）：導入中システム50→84、保守下の稼働済み48→59、全社営業CF 8億6,690万→6億8,020万ドル[^source-5]。既存ロボット導入の一次証拠だが、汎用モデル転移や物理RSIの直接証拠ではない。
- SK hynix 6-K（2026-11-16）：自己株式23,693,272株の消却後、発行済み株式706,799,093株[^source-8]。価格比較の入力の一部であり、陳腐化の証拠ではない。

## 確認・反証の観測条件

構造化された観測・反証の全一覧は [ASIへのハードベット（生成）](../generated/asi-hard-bet.md) を参照。ここでは要点だけを示す。

**確認する観測**

1. **進歩率**：独立ベンチマークで能力向上が加速し、2027年に向けて Letter 5 の主張に近づくか。ラボ内利用の集中（opex過半・利用シェア1/3超）と非同期マルチエージェントの定着。
2. **物理タスクへの転移**：同一の汎用モデルが複数タスク・拠点・ハードで商用稼働するか（テーマ1の T1〜T4）。
3. **計算・メモリ・電力の契約と単価**：契約単価・価格上限・認定済み能力・投資後現金・スポット `$/kWh`・代替採用（テーマ3・4）。
4. **価値捕捉と現金**：モデル世代別売上、粗利率、契約期間、陳腐化前に投下資本を回収できる短期現金。
5. **陳腐化の兆候**：知的財産・人的資本・経営能力・物理資本の価値低下、優位期間の短縮、実質割引率の上昇。新しい希少性（検証済み/実世界データ、設計IP、電力、制度/信頼）への単価・粗利率・契約の移動。

**何が反証するか**

- 進歩率の加速が頭打ちになる、またはAI研究自動化の効果が既存業務の時短に留まる。
- 安全ペーシング約2倍減速・全面停止テール約10%・規制・重大事故で進歩・導入・投資が止まる（Letter 5 Id–Ie, pp. 54–68）[^source-1]。
- 2027年の第1ループ加速が観測されず、2028年以降の物理RSI・汎用モデル転移が一次証拠で確認できない。
- ASI由来の陳腐化が観測されず、既存優位の長期DCFが維持される。実質割引率が上がらない。
- 新しい希少性が代替・増産・オープン化でコモディティ化し、単価と粗利率が崩れる。AI投資が一巡する。

## テーマとの接続

| テーマ（順位・状態） | 接続する賭けクレーム | 接続の意味 |
| --- | --- | --- |
| 1. ロボットのかしこさ（本命） | `physical-rsi`, `obsolescence-four-pillars` | 物理RSI・ロボット建屋の主戦場。物理資本の陳腐化も受ける。 |
| 2. AI研究開発の自動化（有力） | `loop1-rsi` | 第1ループの中心メカニズム。 |
| 3. メモリ・推論計算の詰まり（有力） | `new-scarcity-migration`, `ai-infrastructure-demand` | 新しい希少性（メモリ・推論計算のボトルネック）と周辺一次証拠。 |
| 4. 電力・供給曲線の代替（有力） | `new-scarcity-migration`, `ai-infrastructure-demand` | 新しい希少性（電力・供給曲線の代替）と AI 計算需要。 |
| 5. ASIによる陳腐化と新しい希少性（探索） | `obsolescence-four-pillars`, `new-scarcity-migration` | 陳腐化4柱と新しい希少性の直接テーマ。 |

**順位はこの賭けから自動計算しない。** テーマの順位・状態は `seeds/themes.csv` と各テーマの一次観測・反証条件で決める。賭けは探索の方向を定める上位仮説であり、個別テーマの状態・順位や企業判定を証拠なしに固定する結論ではない。

各テーマの「次の1単位を利益が出る状態で動かす機能」と「解いても誰がタダで配れるか」は `seeds/theme_distribution.csv` に1行ずつ持ち、顧客が払う成果指標と残る堀を [contract.md](../contract.md) の必須入力にする。機能が解けたことを売り手の粗利・更新単価と同一視しない。

## 証拠の区分

| 区分 | 扱い | 例 |
| --- | --- | --- |
| Letter 5・2024年原典の主張 | 検証前の入力。事実・確認済みと混同しない。 | 2027年の進歩加速、2028年以降の物理RSI、陳腐化4柱と実質割引率上昇、安全ペーシング・停止リスク[^source-1][^source-2]。 |
| 確認済み一次事実 | 判断時点より前に公表された原資料の数値・契約条件。 | NVIDIA Q3 FY27 の全社売上・粗利率・営業CF、SK hynix Q3 2026 の営業利益・長期契約、Symbotic FY26 の導入数・営業CF、Anthropic の計算調達[^source-3][^source-4][^source-5][^source-6][^source-7]。 |
| 本リポジトリの方向仮説・推論 | 反証の対象。テーマの因果・順位・観測条件も含む。 | ASIへのハードベット、AGIは通過点という見方、新しい希少性の候補、利益移動の役割分担。 |
| 未確認 | 未観測の論点。次の一次資料と判定が動く条件を添える。 | 汎用モデルの転移性能、陳腐化4柱の直接証拠、新しい希少性の捕捉、実質割引率上昇の実測、物理RSIの発生、市場の織り込み。 |

## 更新の手順

研究の流れは **拾う → テーマ化 → 反証可能 → 順位 → 企業で検証 → 更新** である。新しい一次観測が入ったら、影響するクレームの証拠状態、テーマの観測・反証条件、テーマ状態・順位、企業検証（補助層）だけを更新し、旧判断と根拠を残す。片方の崩壊で対立候補を自動的に優位にしない。新しい証拠がない再実行では、順位・状態・生成物を変えない。

## 関連ノート

- [MISSION｜ASIへの賭けと次の大テーマを定義する目的・不変条件・完成基準](../MISSION.md)
- [BIBLES｜出発点の原典と抽出した因果鎖](../BIBLES.md)
- [Big Theme Radar｜5候補テーマの比較・順位・観測条件](big-themes.md)
- [ASIへのハードベット（構造化・生成）](../generated/asi-hard-bet.md)
- [テーマ契約とASIハードベット層・原典外テーマの受け入れ](../contract.md)
- [テーマブリーフのテンプレート](../templates/theme-brief.md)
- [ロボットのかしこさ](themes/robot-intelligence.md) · [AI研究開発の自動化](themes/ai-rd-automation.md) · [メモリ・推論計算の詰まり](themes/memory-and-inference-compute.md) · [電力・供給曲線の代替](themes/power-and-substitution.md) · [ASIによる陳腐化と新しい希少性](themes/asi-obsolescence-and-new-scarcity.md)
- [Letter 5の判断構造と原典外への適用](cash-before-obsolescence.md) · [HBM・電力・スポット計算量の供給制約整理](hbm-and-power-bottlenecks.md)

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf
[^source-2]: https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf
[^source-3]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
[^source-4]: https://news.skhynix.com/en/q3-2026-business-results/
[^source-5]: https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm
[^source-6]: https://www.anthropic.com/news/google-broadcom-partnership-compute
[^source-7]: https://www.anthropic.com/news/higher-limits-spacex
[^source-8]: https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm
