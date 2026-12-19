---
type: ConstraintStudy
id: hbm-and-power-bottlenecks
title: HBM・電力・スポット計算量の供給制約整理
description: Situational Awareness (2024) と Letter 5 (2026) のボトルネック連鎖を物理原単位・リードタイム・供給曲線代替・価値捕捉で整理する比較前調査。
status: draft
x-aschenbrenner-cutoff-date: "2026-11-24"
sources:
  - id: source-1
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=86"
    title: "Letter 5 IIb: SK Hynix and the memory complex (pp. 86–97)"
  - id: source-2
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=98"
    title: "Letter 5 IIc: Spot compute — rising $/kWh (pp. 98–105)"
  - id: source-3
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=154"
    title: "Letter 5 Appendix A: Power — Siemens Energy to Bloom Energy (pp. 154–156)"
  - id: source-4
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2024-06-06"
    resource: "https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf#page=75"
    title: "Situational Awareness (2024) IIIa: Racing to the Trillion-Dollar Cluster (pp. 3, 75–88)"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "SK hynix Q3 2026 Business Results"
  - id: source-6
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-17"
    resource: "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"
    title: "NVIDIA Q3 FY27 Financial Results"
---

# HBM・電力・スポット計算量の供給制約整理

テーマのスタック別利益移動と、確認後の個別企業比較（`type: Research`）を支える制約整理として、AIスケーリングレジームごとに物理需要がどこで詰まり、どのリードタイム・供給曲線上の代替・契約条件が価値捕捉と優位寿命を決めるかを記録する。

**テーマ別の位置づけ**：[Big Theme Radar](big-themes.md)、[メモリ・推論計算の詰まり](themes/memory-and-inference-compute.md)（[構造化](../../generated/theme-memory-and-inference-compute.md)）、[電力・供給曲線の代替](themes/power-and-substitution.md)（[構造化](../../generated/theme-power-and-substitution.md)）。

## ボトルネック間の接続

- [HBM認定済み生産能力](../generated/hbm-capacity.md)：強化学習（RL）と長時間エージェント推論がフロンティアラボ計算量の約87%（4Q26時点、事前学習13%）を占める転換[^source-1]によりメモリ帯域・容量原単位が急増する一方、認定済み能力の増産にはファブ建設・顧客認定のラグがある。SK hynixは2027〜2028年生産能力の過半の長期契約を確保しつつも、価格上限付き契約の割合が未開示のため捕獲率（`capture_share`）は未確認としている[^source-5]。DRAM不足が深刻化すると、KVキャッシュ退避向けのNAND/HBFや光スケールアップ接続など供給曲線上の代替へ波及し得る[^source-1]。
- [高圧変圧器生産能力](../generated/transformer-capacity.md)：10GW〜100GW級クラスターへの電力需要増に対し、送配電網と高圧変圧器が上流の物理上限になり得る[^source-4]。
- [発電・電力供給曲線上の代替能力](../generated/power-generation-capacity.md)：ガスタービンは受注残が3年以上埋まっても長期固定価格で売り切ると上振れ露出が消えるため、電力不足と価格上昇が進むほど燃料電池など半導体型に増産できる代替電源が供給曲線上で採算圏に入る[^source-3]。
- [短期変動価格計算能力](../generated/spot-compute-capacity.md)：RSIにより推論1kWh当たり価値が上がる局面では、長期固定契約で枠を縛られた設備より短期・変動価格の計算能力に超過回収が集中し得る一方、需要急減時は最初に削減対象となる[^source-2]。
- [AIアクセラレータ設計IP・ソフトウェア互換優位](../generated/accelerator-design-ip.md)：チップ設計や移植（例：AMD環境立ち上げの日数短縮）をAI自身が高速化すると、ハード供給不足より先に設計・ソフト互換の堀が縮む可能性がある[^source-1]。

## 未確認の物理原単位（次の観測点）

[制約ノードの経済モデル](../models/intermediate/int_constraint_supply_dynamics.sql) に対して、比較日（2026-11-23）時点で一次開示から確認済みの「AI単位当たり物理原単位」「認定済み能力」「四半期増産量」「リードタイム月数」は未充填のため、`seeds/constraint_node_economics.csv` では数値を空欄（`unobservable`）に保ち、推測値で埋めない。NVIDIAの当期全社決算[^source-6]は背景事実として区別し、GPU単体の需要やHBM原単位の直接証拠には使わない。

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=86
[^source-2]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=98
[^source-3]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=154
[^source-4]: https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf#page=75
[^source-5]: https://news.skhynix.com/en/q3-2026-business-results/
[^source-6]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
