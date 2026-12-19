---
type: ThesisReview
id: asi-obsolescence-and-new-scarcity
title: "ASIによる陳腐化と新しい希少性：知財・人的資本・経営・物理資本の価値が崩れ、利益はどこへ移るか"
description: "ASIが知的財産・人的資本・経営能力・物理資本を陳腐化させ、実質割引率を押し上げる一方で、新しい希少性へ利益が移るかを、Letter 5の主張・確認済み一次事実・推論・未確認に分けて整理する。"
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
    title: "NVIDIA Q3 FY27 Financial Results (background only)"
  - id: source-4
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "SK hynix Q3 2026 Business Results (background only)"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-04-06"
    resource: "https://www.anthropic.com/news/google-broadcom-partnership-compute"
    title: "Anthropic and Google/Broadcom compute partnership (background only)"
  - id: source-6
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-05-06"
    resource: "https://www.anthropic.com/news/higher-limits-spacex"
    title: "Anthropic higher limits with SpaceX compute (background only)"
---

# ASIによる陳腐化と新しい希少性

**結論（2026-11-24 時点）：テーマ状態は「探索」、調査優先度は5位。** このテーマは ASI へのハードベットの中心的な含意であり、Letter 5 の IIe（pp. 110–121）が描く陳腐化の因果と、そこから利益が新しい希少性へ移るという問いを扱う。ただし現時点で、陳腐化4柱や新しい希少性の捕捉を直接確認する一次証拠はリポジトリ内にない。既存の一次事実（NVIDIA Q3 FY27、SK hynix Q3 2026、Anthropic の計算調達）は計算・メモリ需要の強さと供給網の現金を示すが、ASI 由来の陳腐化や利益移動の直接証拠ではない。したがって原典の主張と本リポジトリの推論を分け、探索テーマとして観測条件を先に置く。個別企業はテーマ確認後に9軸で検証する（ここは買いリストではない）。

判断時点は 2026-11-24、一次証拠は 2026-11-23 までに公表されたものに限る。以下の「確認済み」「Letter 5 の主張」「本リポジトリの推論」「未確認」を混同しない。

**共通の問い（次の1単位を利益が出る状態で動かす機能と無料配布）**：このテーマの「次の1単位」は、陳腐化が速い環境で次の資本投下を利益が出る状態で回収することにある。顧客が払うのは陳腐化前回収と新しい希少性の単価・粗利率・契約更新である。汎用モデル・クラウド標準機能への同梱、オープンウェイト、内製・代替技術、オープンデータが希少性を無料配布すれば、静的IP・固定契約には残らない（本リポジトリの推論。無料配布・価値捕捉の一次証拠は未確認）。

## 1. 何が変わるのか

- **陳腐化4柱（Letter 5 の主張）**：Letter 5 は、ASI が知的財産・人的資本・経営能力を先に陳腐化させ、ロボット建屋が進めば物理資本の再調達原価も崩すとし、高リターン投資が実質割引率を押し上げると論じる（IIe, pp. 110–121）[^source-1]。ゆえに長期 DCF の代わりに、陳腐化前の短期キャッシュ回収（abbreviated DCF）を投資基準とする（IIa, pp. 71–85; IIe）[^source-1]。
- **フロンティア更新と静的価値の侵食（Letter 5 の主張）**：直近6か月のモデルが売上の8割超を生むラボ層を「航空会社ではなくジェットエンジン」とみなす一方（IIa, pp. 71–85）[^source-1]、更新が6か月単位になれば静的 IP・人的 R&D 労働・旧世代モデル・設計/移植の互換優位の価値も早く失われる（Ia; IIe）[^source-1]。AI がチップ設計・ソフト移植を高速化すると、ハード供給不足より先に設計・ソフト互換の堀が縮み得る（既存の制約ノード [accelerator-design-ip](../../generated/accelerator-design-ip.md)）。
- **物理資本の陳腐化は条件付き（Letter 5 の主張）**：物理資本の再調達原価が崩れるのはロボット建屋が進んだ後であり、2028年以降の物理 RSI の波及が前提になる（Ia; IIc, p. 101; IId, pp. 106–109; IIe）[^source-1]。
- **新しい希少性の探索（本リポジトリの推論）**：陳腐化する側から利益が抜ける先は、計算・メモリ・電力の供給制約と、検証済みデータ・実世界データ・設計 IP・制度/信頼など、代替しにくく蓄積・検証・物理制約に紐づく資源であり得る。これは Letter 5 が個別に確定したリストではなく、原典の外も含めて同じ手順でテーマ化して検証する仮説である。
- **2024年原典との接続**：2024年原典は物理計算量約0.5 OOM/年＋アルゴリズム効率約0.5 OOM/年＋unhobblingで2027年AGI到達を予測し、10GW〜100GW級クラスター競争を描いた[^source-2]。Letter 5 はその延長上で ASI と陳腐化を置く。いずれも予測であり確認済み事実ではない。

## 2. 因果メカニズムと利益の移動

| 役割 | 誰・何が該当するか | 根拠と状態 |
| --- | --- | --- |
| **受益：フロンティアモデル層（陳腐化前の短期現金）** | 6か月先行のモデルを課金できるラボ/モデル提供者。 | Letter 5 の主張（IIa, pp. 71–85）[^source-1]。優位期間は短く、陳腐化前の短期現金回収が基準。売上構成・`$/kWh`・粗利率の一次開示は未確認（多くは非上場）。 |
| **受益：新しい希少性（検証済み・実世界データ、設計IP、制度・信頼）** | 代替しにくく検証・制度・物理制約に紐づくデータ・設計IP・制度/信頼の保有者。 | 本リポジトリの推論。具体的な捕捉主体と単価は未確認。 |
| **受益：計算・メモリ・電力の制約ノード** | 供給制約が単価・契約・現金に現れる供給網。 | 周辺の一次事実は NVIDIA Q3 FY27 全社売上1,158億ドル（前年同期比103%増）・GAAP粗利率74.8%・営業CF−設備投資438.31億ドル[^source-3]、SK hynix Q3 2026 営業利益83.3338兆ウォン・2027〜2028年生産能力の過半の長期契約[^source-4]、Anthropic の TPU 追加調達[^source-5]と SpaceX 計算力確保[^source-6]。ただし全社値・調達契約であり、製品別の価格上限・投資後現金・ASI 由来の需要成分は未確認。 |
| **支払う側：AI導入企業・旧資産/スキル保有者・固定契約の買い手** | AI を導入する企業、陳腐化する資産・スキルの保有者、固定価格・長期契約の買い手。 | 本リポジトリの推論。節減が契約・競争で顧客へ渡る場合がある。 |
| **代替：増産・代替技術・オープンウェイト・内製** | 増産、NAND/HBF・光接続・燃料電池などの代替技術、オープンウェイト、内製。 | 本リポジトリの推論。既存テーマ3・4の [supply-curve-substitution](../../generated/supply-curve-substitution.md) と [lead-time-bottleneck](../../generated/lead-time-bottleneck.md)。 |
| **代替・コモディティ化：知的財産・人的資本・経営能力・物理資本** | 陳腐化4柱と、静的 IP・人的 R&D 労働・旧世代モデル。 | Letter 5 の主張（IIe, pp. 110–121; IIa, pp. 71–85）[^source-1]。既存仮説 [frontier-shift-obsolescence](../../generated/frontier-shift-obsolescence.md)。 |
| **代替・コモディティ化：固定価格・上限付き契約の上振れ** | 長期固定の計算枠・設備の超過回収。 | 本リポジトリの推論。既存の [spot-compute-capacity](../../generated/spot-compute-capacity.md) と [HBM・電力の制約整理](../hbm-and-power-bottlenecks.md)。 |

**利益移動の要点（本リポジトリの推論）**：供給網の一部では現在すでに高い売上・粗利率・現金が観測できる[^source-3][^source-4]。しかしそれは現在のボトルネックの現金であり、ASI による陳腐化4柱の進行や、新しい希少性のどれが持続的な価格決定力を持つかを示すものではない。陳腐化が速いなら長期の超過利益を前提にせず、どの希少性が陳腐化前に現金を回収できるかを一次資料で確認する。

## 3. 成立条件と先行観測

| 観測 | 確認できれば（支持・確認方向） | 反証・逆転（テーマ縮小） | 証拠状態 | 一次資料・時期 |
| --- | --- | --- | --- | --- |
| **O1 陳腐化4柱の直接証拠**（`asi-o1-four-pillar-obsolescence`） | 企業開示・契約・価格・人員/特許/設備データで、既存IP・人的資本・経営能力・物理資本の価値低下または優位期間短縮、実質割引率上昇の一次証拠が確認できる | 陳腐化が観測されず、既存優位の長期DCFが維持される。実質割引率が上がらない | 未確認 | 企業の10-K/10-Q・減損・M&A・設備再調達・契約期間、特許/人員開示、実質金利データ。次回以降の開示から継続確認 |
| **O2 陳腐化前の現金回収**（`asi-o2-frontier-cash-recovery`） | 直近モデル世代・短期契約・変動価格で、陳腐化前に投下資本を回収する現金創出が一次開示で確認できる | 長期固定契約・設備の減損・回収期間の長期化で陳腐化前回収が成立しない | 未確認 | フロンティア企業・供給網の四半期開示、契約期間、設備投資と回収。次回以降の四半期・通期開示 |
| **O3 新しい希少性の価格・現金捕捉**（`asi-o3-new-scarcity-capture`） | 新しい希少性のいずれかで、代替困難な供給に対し単価・粗利率・契約単価または更新率の改善が一次開示で確認できる | 代替・増産・オープン化で単価と粗利率が崩れ、希少性プレミアムが残らない | 未確認 | 各社のセグメント開示・契約条件・価格表、データ/設計IP/電力/制度関連の一次資料。次回以降の四半期・通期開示 |
| **O4 実質割引率と優位期間**（`asi-o4-rate-and-horizon`） | 実質割引率の上昇と、設備・知財・契約の経済寿命短縮が、市場金利・契約期間・減損/償却の一次データで確認できる | 実質割引率・優位期間に大きな変化がない | 原典の主張 | FRED等の実質金利、企業の契約期間・償却・減損開示。継続観測 |
| **O5 物理資本の陳腐化**（`asi-o5-physical-capital-obsolescence`） | ロボット建屋や物理RSIにより、既存の物理資本・設備の再調達原価や稼働経済性が崩れたことが一次開示・価格・契約で確認できる | 2028年以降も物理RSIが観測されず、物理資本の再調達原価・経済寿命に変化がない | 原典の主張 | ロボット・設備・不動産・製造企業の開示、生産性統計、物理RSIの一次証拠。2027〜2028年以降の継続観測 |

**判断を動かす条件**：テーマを「探索」から「有力」以上へ上げるには、O1 の陳腐化4柱の直接証拠と O3 の新しい希少性への価格・現金捕捉が一次開示で確認できることが必要。O1 が確認できず O3 も代替・増産で崩れるなら、テーマの優先度を下げる。2028年以降の物理 RSI が確認できない間は O5 を確認済みにしない。**デモ・調達発表・全社売上や粗利率の高さを、陳腐化や新しい希少性の確認済み証拠に代えない。**

## 4. 既知・織り込み・未確認

- **確認済み一次事実**：NVIDIA Q3 FY27 の全社売上1,158億ドル（前年同期比103%増）・GAAP粗利率74.8%・営業CF 482.53億ドル−設備投資44.22億ドル＝438.31億ドル[^source-3]、SK hynix Q3 2026 営業利益83.3338兆ウォン・長期契約[^source-4]、Anthropic の TPU 追加調達[^source-5]と SpaceX 計算力確保[^source-6]。**いずれも陳腐化4柱や新しい希少性の直接証拠ではなく、現在の計算・メモリ需要と供給網の現金を示す背景事実である。**
- **Letter 5 の主張**：ASI が知的財産・人的資本・経営能力・物理資本を陳腐化させ実質割引率を押し上げる（IIe, pp. 110–121）、直近6か月のモデルが売上の8割超を生む（IIa, pp. 71–85）、2027年に Loop 1 RSI・2028年以降に物理 RSI（Ia; IIc, p. 101; IId, pp. 106–109）、安全ペーシング約2倍減速・全面停止テール約10%（Id–Ie, pp. 54–68）[^source-1]。2024年原典は2027年AGI到達と10GW〜100GW級クラスターを予測[^source-2]。
- **本リポジトリの推論**：新しい希少性の候補（検証済み/実世界データ、設計IP、電力、制度・信頼）、スタック別の利益移動、順位5位・状態「探索」、O1〜O5 の観測条件。
- **市場の織り込み**：未確認。本リポジトリで陳腐化・新しい希少性について日付付きの株価・現金比較を行っていない。
- **未確認**：陳腐化4柱の直接証拠、実質割引率上昇の実測、新しい希少性の捕捉主体・単価・持続、製品別の価格上限と投資後現金、物理 RSI の発生、安全ペーシング・停止の発生確率、市場が織り込む期待。既存比較 [memory-capture](../../generated/memory-capture.md) は比較入力の欠損で `needs_evidence`。

## 5. 次の一次資料

1. **企業の10-K/10-Q・減損・M&A・設備再調達・契約期間・償却**：知財・人的資本・経営・物理資本の価値低下、優位期間短縮、実質割引率上昇の直接証拠を確認する。
2. **特許・人員・スキル・経営に関する一次データ**：陳腐化4柱のうち知財・人的資本・経営能力の変化を追う。
3. **実質金利・割引率データ**（FRED等の公式統計）：Letter 5 の実質割引率上昇の主張を観測する。
4. **新しい希少性の単価・粗利率・契約・投資後現金**：NVIDIA・SK hynix・Micron・Samsung・クラウドのセグメント開示、契約条件、価格表、データ/設計 IP/電力/制度・信頼に関わる一次資料。
5. **物理 RSI・ロボット建屋の一次証拠**：2027〜2028年以降の半導体・ロボット・設備企業の技術報告・生産開示。
6. **政策・事故・安全ペーシングの一次文書**：進歩・陳腐化が止まるリスクを確認する。

## ASIへのハードベットとの接続

このテーマは [ASIへのハードベット](../asi-hard-bet.md) のクレーム `obsolescence-four-pillars`（陳腐化4柱と実質割引率上昇）と `new-scarcity-migration`（新しい希少性・制約への利益移動）、`agi-waypoint`（AGIは通過点）に接続する。研究の流れ（拾う → テーマ化 → 反証可能 → 順位 → 企業で検証 → 更新）では、まず原典の陳腐化命題を因果と観測条件へ分解し（拾う・テーマ化・反証可能）、直接証拠がないため順位5位・探索とし、企業検証の前にテーマ確認を待つ段階である。テーマの順位は賭けから自動決定せず、`seeds/themes.csv` の調査優先度と本ブリーフの一次証拠で決める。

構造化ビューは [generated/theme-asi-obsolescence-and-new-scarcity.md](../../generated/theme-asi-obsolescence-and-new-scarcity.md)、賭けの構造化は [generated/asi-hard-bet.md](../../generated/asi-hard-bet.md)。

## 関連ノート

- [Big Theme Radar](../big-themes.md)
- [ロボットのかしこさ](robot-intelligence.md) · [AI研究開発の自動化](ai-rd-automation.md) · [メモリ・推論計算の詰まり](memory-and-inference-compute.md) · [電力・供給曲線の代替](power-and-substitution.md)
- [ASIへのハードベット](../asi-hard-bet.md)
- [Letter 5の判断構造と原典外への適用](../cash-before-obsolescence.md)（[章ごとの索引](../cash-before-obsolescence.md#letter-5の判断を章ごとにたどる)、pp.110–121 の陳腐化）
- [HBM・電力・スポット計算量の供給制約整理](../hbm-and-power-bottlenecks.md)
- [構造化テーマビュー（生成）](../../generated/theme-asi-obsolescence-and-new-scarcity.md) · [構造化テーマレーダー](../../generated/theme-radar.md)
- [frontier-shift-obsolescence](../../generated/frontier-shift-obsolescence.md) · [accelerator-design-ip](../../generated/accelerator-design-ip.md) · [spot-compute-capacity](../../generated/spot-compute-capacity.md)
- [MISSION](../../MISSION.md) · [BIBLES](../../BIBLES.md) · [テーマ契約と9軸の補助契約](../../contract.md)

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf
[^source-2]: https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf
[^source-3]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
[^source-4]: https://news.skhynix.com/en/q3-2026-business-results/
[^source-5]: https://www.anthropic.com/news/google-broadcom-partnership-compute
[^source-6]: https://www.anthropic.com/news/higher-limits-spacex
