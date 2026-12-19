---
type: ThesisReview
id: ai-rd-automation
title: "AI研究開発の自動化（Loop 1 RSI）：フロンティア層の「ジェットエンジン」と推論計算への価値移動"
description: "AIがAI研究開発を自動化する転換を、進歩率・計算量シフト・フロンティア層の課金・供給網への利益移動・確認と反証の観測条件で整理する。"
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
    x-aschenbrenner-publication-date: "2026-04-06"
    resource: "https://www.anthropic.com/news/google-broadcom-partnership-compute"
    title: "Anthropic and Google/Broadcom compute partnership"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-05-06"
    resource: "https://www.anthropic.com/news/higher-limits-spacex"
    title: "Anthropic higher limits with SpaceX compute"
  - id: source-6
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "SK hynix Q3 2026 Business Results"
---

# AI研究開発の自動化（Loop 1 RSI）

**結論（2026-11-24 時点）：テーマ状態は「有力」、調査優先度は2位。テーマとしては巨大で、原典の因果も明確。** AIがAI研究を自動化すると、進歩の律速は人間の研究者から計算・電力・事後学習/推論へ移り、利益は「6か月先を行くフロンティアモデル層」とその供給網（推論計算・メモリ・電力）に移る。ただしフロンティア層の多くは非上場で、上場市場で観測できるのは主に供給網側であり、テーマ3（メモリ・推論計算）・テーマ4（電力）と重なる。個別企業はテーマ確認後に9軸で検証する（ここは買いリストではない）。

判断時点は 2026-11-24、一次証拠は 2026-11-23 までに公表されたものに限る。

**共通の問い（次の1単位を利益が出る状態で動かす機能と無料配布）**：このテーマの「次の1単位」は次のモデル世代を利益が出る状態で学習・展開することにある。顧客が測るのはベンチマーク点数ではなく、モデル世代別売上・$/kWh・粗利率・タスク自動化の改善である。機能が解けても、オープンウェイト・API/クラウド標準機能への同梱・無料枠・計算抱き合わせで無料配布されれば、モデル提供者に粗利・更新単価は残らず、価値は計算・メモリ・電力の供給制約や顧客契約へ移り得る（本リポジトリの推論。無料配布・価値捕捉の証拠は未確認）。

**ASIへのハードベットとの接続**：このテーマは [ASIへのハードベット](../asi-hard-bet.md) のクレーム `loop1-rsi`（AI研究開発の自動化による自己加速）に接続する。研究の流れ（拾う → テーマ化 → 反証可能 → 順位 → 企業で検証 → 更新）では、進歩率・計算量シフト・フロンティア層の課金を観測条件へ落とし、テーマ3・4の供給網と接続しながら検証する位置にある。テーマの順位は賭けから自動決定せず、`seeds/themes.csv` の調査優先度と本ブリーフの一次証拠で決める。構造化ビューは [generated/theme-ai-rd-automation.md](../../generated/theme-ai-rd-automation.md)、賭けの構造化は [generated/asi-hard-bet.md](../../generated/asi-hard-bet.md)。

## 1. 何が変わるのか

- **第1ループ（Loop 1 RSI）**：AIによるR&D自動化で、2027年にアルゴリズム進歩が約1.5 OOM/年へ加速し、物理計算量約0.5 OOM/年と合わせて合計約2.0 OOM/年（「1年で3年分」、範囲2〜6年）に達する（Letter 5 Ia, pp. 10–31; IIc, p. 101）[^source-1]。2024年原典の「物理計算量約0.5 OOM/年＋アルゴリズム効率約0.5 OOM/年＋unhobbling」から、進歩の駆動源が人間からAI自身へ移る[^source-2]。
- **非同期マルチエージェント（HPMA）と集中利用**：同期的な「仮想インターン」から非同期マルチエージェント群へ移り、ラボ内利用がopex過半・Claude利用の1/3超（Fortune 500は<0.1%）と集中する（Ib–Ic, pp. 32–53）[^source-1]。
- **計算量の事後学習・RL・推論へのシフト**：4Q26でフロンティアラボ計算量の約87%が事後学習・RL・推論（事前学習13%）を占める（IIb Fig. 47, p. 89; IIc, p. 101）[^source-1]。
- **設計・移植の高速化**：AIがチップ設計や移植（例：AMD環境立ち上げの日数短縮）を高速化すると、ハード供給不足より先に設計・ソフト互換の堀が縮む（既存の制約ノード [accelerator-design-ip](../../generated/accelerator-design-ip.md)）[^source-1]。
- **2028年以降**：物理RSI（チップ設計・ロボット建屋）が第2ループとして波及する（Letter 5 Ia; IIc, p. 101）[^source-1]。ロボット側は [ロボットのかしこさ](robot-intelligence.md) を参照。

## 2. 因果メカニズムと利益の移動

Letter 5 は、直近6か月のモデルが売上の8割超を生むラボ層を「航空会社ではなくジェットエンジン」とみなし、6か月先行の価格決定力を評価する（IIa, pp. 71–85）。同時に、ASIは知的財産・人的資本・経営能力・物理資本の4柱を陳腐化させ、実質割引率を押し上げる（IIe, pp. 110–121）[^source-1]。

| 役割 | 誰・何が該当するか | 根拠と状態 |
| --- | --- | --- |
| **受益：フロンティアモデル層** | 6か月先行のモデルを課金できるラボ/モデル提供者。直近モデル世代が売上の大部分を占める。 | Letter 5 の主張（IIa, pp. 71–85）。売上構成・$ /kWh・粗利率の一次開示は未確認（多くは非上場）。 |
| **受益：推論計算・チップ** | 事後学習・RL・推論・エージェント実行の計算を供給する事業者。需要は増えるが代替チップとの競争もある。 | NVIDIA Q3 FY27 全社売上1,158億ドル（前年同期比103%増）、GAAP粗利率74.8%、営業CF 482.53億ドル−設備投資44.22億ドル＝438.31億ドル[^source-3]。Anthropic は4月6日にTPU追加調達[^source-4]、5月6日にSpaceXから計算力確保[^source-5]。代替採用とNVIDIA需要増は同時に起こり得る（[既存研究](../cash-before-obsolescence.md)）。 |
| **受益：メモリ・電力** | 推論・RLでメモリ帯域/容量と電力を消費する供給網。 | テーマ3・4へ。SK hynix Q3 2026 営業利益83.3338兆ウォン、2027〜2028年生産能力の過半の長期契約[^source-6]。物理需要の詳細は未確認。 |
| **支払う側** | AIを導入する企業、遅れるモデル提供者、計算・電力を買う利用者。 | 企業導入の収益化・$ /kWh は未確認。 |
| **代替・コモディティ化** | 人的R&D労働、静的ソフトウェアIP、アクセラレータ設計・移植の互換優位、旧世代モデル。 | Letter 5 の主張（Ib–Ic; IIa; IIe）と既存の [frontier-shift-obsolescence](../../generated/frontier-shift-obsolescence.md)。 |

**本リポジトリの推論**：上場市場での分かりやすい受益は供給網（計算・メモリ・電力）に寄るが、そこは既にテーマ3・4として独立に追っている。このテーマ固有の上振れは「フロンティア層の6か月先行がどれだけ長く続き、$ /kWh と粗利率に残るか」にあり、そこが最も観測しにくい。

## 3. 成立条件と先行観測

| 観測 | 何が確認できれば支持か | 何が出れば反証か | 一次資料・時期 |
| --- | --- | --- | --- |
| アルゴリズム進歩の加速 | 独立ベンチマークで能力向上が加速し、2027年に約1.5 OOM/年（合計約2.0 OOM/年）へ向かう証拠 | 進歩が従来ペース以下に鈍化する、または安全ペーシング・停止が入る | 公開評価・技術報告・独立再現。2027年に向けて継続観測（Letter 5 の予測） |
| フロンティア層の課金 | モデル世代別売上比率で直近6か月モデルが8割超、$ /kWh・粗利率が高止まり、顧客が世代更新を継続 | フロンティア優位が6か月以内に縮小し、$ /kWh と粗利率が崩れる。オープンウェイトが価格を押し下げる | ラボの公開開示・API価格・企業導入事例。多くは非上場で入手困難 |
| 集中利用・HPMA | ラボ内利用がopex過半・利用シェア1/3超、非同期マルチエージェントが実務で定着 | 利用が外部企業へ広がらず、ラボ内の生産性向上が頭打ち | ラボの利用開示、API/企業契約、導入企業の開示 |
| 計算量シフト | 事後学習・RL・推論が計算量の大半（4Q26で約87%）を占め続け、$ /kWh が上昇 | 推論効率化で計算量当たりコストが急減、または需要が一巡する | NVIDIA・SK hynix・クラウドの開示、クラウド $ /kWh |
| 設計・移植優位の侵食 | チップ設計・ソフト移植サイクルの短縮が確認される | 設計・互換の堀が想定より長く維持される、または設計自動化が供給制約を解消しない | 半導体・ソフトウェア企業の開示、既存の [accelerator-design-ip](../../generated/accelerator-design-ip.md) |
| ペーシング・停止 | （反証方向）安全ペーシング約2倍減速、全面停止テール約10%、規制・重大事故 | 進歩・導入・投資が止まる | 政策・事故報告・規制。Letter 5 Id–Ie, pp. 54–68[^source-1] |

**判断を動かす条件**：テーマを「確認済み」へ上げるには、独立ベンチマークの加速と、フロンティア層または供給網の $ /kWh・粗利率・契約単価の改善が一次開示で揃うこと。フロンティア優位の縮小、オープンウェイトによる価格崩壊、ペーシング/停止、供給網の粗利率低下が観測されれば順位を下げる。

## 4. 既知・織り込み・未確認

- **確認済み一次事実**：NVIDIA Q3 FY27 の全社業績[^source-3]、Anthropic の TPU 追加調達と SpaceX 計算力確保[^source-4][^source-5]、SK hynix Q3 2026 の営業利益と長期契約[^source-6]。NVIDIAの全社決算は GPU 単体や $ /kWh の直接証拠ではなく、Anthropic の調達契約だけでは稼働量・移行率・実現単価は分からない（[既存研究](../cash-before-obsolescence.md)）。
- **Letter 5 の主張**：2027年のアルゴリズム進歩約1.5 OOM/年、合計約2.0 OOM/年（範囲2〜6年）、4Q26の87%シェア、ラボ層の「ジェットエンジン」性、市場が0.3x–0.6x年を織り込むこと[^source-1]。
- **市場の織り込み**：本リポジトリの価格モデルでは未検証。フロンティア層は主に非上場で価格比較ができない。
- **未確認**：フロンティア層のモデル世代別売上・$ /kWh・粗利率、ラボ内利用シェア、RL/推論87%シェアの持続、独立したアルゴリズム進歩の加速、企業導入の収益化、計算契約の稼働率、チップ設計サイクルの短縮幅。

## 5. 次の一次資料

- フロンティアラボの公開技術報告・評価・利用開示、API価格と利用量。
- NVIDIA・AMD・TSMC等の四半期決算とセグメント別売上・粗利率・設備投資。
- Anthropic 等の計算契約の稼働・単価・契約条件。
- SK hynix・Micron・Samsung の契約単価・設備投資・製品別現金（テーマ3）。
- クラウドの計算 $ /kWh、スポット計算価格。
- 規制・事故・安全政策の一次文書（ペーシング/停止リスク）。

## 関連ノート

- [Big Theme Radar](../big-themes.md)
- [ASIへのハードベット](../asi-hard-bet.md)
- [ロボットのかしこさ](robot-intelligence.md) · [メモリ・推論計算の詰まり](memory-and-inference-compute.md) · [電力・供給曲線の代替](power-and-substitution.md) · [ASIによる陳腐化と新しい希少性](asi-obsolescence-and-new-scarcity.md)
- [Letter 5の判断構造と原典外への適用](../cash-before-obsolescence.md)
- [HBM・電力・スポット計算量の供給制約整理](../hbm-and-power-bottlenecks.md)
- [構造化テーマビュー（生成）](../../generated/theme-ai-rd-automation.md) · [構造化テーマレーダー](../../generated/theme-radar.md)
- [frontier-shift-obsolescence](../../generated/frontier-shift-obsolescence.md) · [accelerator-design-ip](../../generated/accelerator-design-ip.md)
- [MISSION](../../MISSION.md) · [BIBLES](../../BIBLES.md) · [テーマ契約と9軸の補助契約](../../contract.md)

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf
[^source-2]: https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf
[^source-3]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
[^source-4]: https://www.anthropic.com/news/google-broadcom-partnership-compute
[^source-5]: https://www.anthropic.com/news/higher-limits-spacex
[^source-6]: https://news.skhynix.com/en/q3-2026-business-results/
