---
type: ConstraintStudy
id: hbm-and-power-bottlenecks
title: HBMと高圧変圧器の供給制約整理
description: Letter 5のボトルネック連鎖を物理原単位・リードタイム・価値捕捉の観点で整理する比較前調査。
status: draft
x-aschenbrenner-cutoff-date: "2026-11-24"
sources:
  - id: source-1
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=89"
    title: "Letter 5: Memory and Power Bottlenecks"
  - id: source-2
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "SK hynix Q3 2026 Business Results"
  - id: source-3
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-17"
    resource: "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"
    title: "NVIDIA Q3 FY27 Financial Results"
---

# HBMと高圧変圧器の供給制約整理

個別銘柄の比較判断（`type: Research`）に入る前段階として、AIスケーリングレジームごとに物理需要がどこで詰まり、どのリードタイムと契約条件が価値捕捉と優位寿命を決めるかを記録する。

## ボトルネック間の接続

- [HBM認定済み生産能力](../generated/hbm-capacity.md)：AI推論・強化学習の拡大（`ai_scaling_regimes`）がメモリ原単位を押し上げる一方、認定済み能力の増産にはリードタイムと顧客認定ラグがある。SK hynixは2027〜2028年生産能力の過半の長期契約を確保しつつも、価格上限付き契約の割合が未開示のため捕獲率（`capture_share`）は保留としている[^source-2]。
- [高圧変圧器生産能力](../generated/transformer-capacity.md)：データセンターの電力需要増に対し、高圧変圧器などの送配電機器が上流の物理上限になり得る[^source-1]。電力制約が先に顕在化すると、GPUやHBMの消化速度も影響を受ける。

## 未確認の物理原単位（保留理由）

[制約ノードの経済モデル](../models/intermediate/int_constraint_supply_dynamics.sql) に対して、比較日（2026-11-23）時点で一次開示から確認済みの「AI単位当たり物理原単位」「認定済み能力」「四半期増産量」「リードタイム月数」は未充填のため、`seeds/constraint_node_economics.csv` では数値を空欄（`unobservable`）に保ち、推測値で埋めない。NVIDIAの当期全社決算[^source-3]は背景事実として区別し、GPU単体の需要やHBM原単位の直接証拠には使わない。

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=89
[^source-2]: https://news.skhynix.com/en/q3-2026-business-results/
[^source-3]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
