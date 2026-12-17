# Aschenbrenner | アッシェンブレナー投資研究

レオポルド・アッシェンブレナー（Leopold Aschenbrenner）の投資思想を起点に、企業・産業・経済を研究する非公式の独立プロジェクトです。本人やSituational Awareness LPとは無関係です。

## MISSION

企業・産業・経済の事実と推論を体系化し、根拠から投資判断を導ける知識基盤を構築する。結論を更新するときは、その結論を支えていたどの前提が新事実で崩れたかを同じ正本に残す。

## 設計

- 主張と根拠を識別子で結び、問いごとに読みやすく表示する。共有根拠は複製しない。
- 主張間の関係は support / extend / qualify / refute / background とする。背景情報を支持証拠として扱わない。
- 推論ごとに成立条件（side-claim）、反証要因（defeater）、残余疑念を記録する。
- 観測対象時点と情報公表・取得時点を区別し、訂正前の情報も再現できるようにする。判断ルールと変換定義はGitの版で固定する。
- 訂正・取消は明示的なイベントとして保持する。差分計算を導入する場合は取消の伝播をデータ契約に含める。dbtの標準mergeだけで削除が伝播するとは仮定しない。
- データ変換・集約はdbtに集約する。独立した採点・検証基盤は追加しない。
- 継続更新は意思決定上の重要性、証拠の不確実性、新証拠の見込み、実行可能性が揃う研究に限定する。終了時は期間と理由を残す。

## 原典と適用範囲

以下は設計レビューに基づく参照候補。原著の独立再確認は未完了。

- [ClaimFlow](https://aclanthology.org/2026.emnlp-main.67/)：主張間の5関係と、限定・拡張による主張の変形。グラフ構造の根拠には用いない。
- [Confidence in Assurance 2.0 Cases](https://arxiv.org/html/2409.10665)：共有下位主張を持つ推論グラフ、成立条件、反証要因、残余疑念。
- [FRED Real-Time Periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html)：データのヴィンテージ管理。
- [DBSP](https://mihaibudiu.github.io/work/budiu-vldb23.pdf)：訂正・取消を含む差分計算のデータ契約候補。実装採用は保留。
- [Cochrane Handbook Chapter 21](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21)：継続研究の開始・終了条件。
- [dbt incremental strategy](https://docs.getdbt.com/docs/build/incremental-strategy)：差分更新の実装制約。
- [Kafstyler](https://github.com/KAFKA2306/kafstyler)：共通運用原則。


## データ契約

| dbtモデル（設計名） | 記録単位 |
|---|---|
| sources | 一次資料ID・URL・版 |
| fact_events | 事実ID・イベントID・観測時点・公表時点・取得時点・操作・値・出典ID |
| claims | 主張ID・版・本文 |
| claim_relations | 起点主張・終点主張・5関係のいずれか・出典 |
| inferences | 推論ID・結論主張・規則のGitコミット |
| inference_inputs | 推論ID・入力主張IDと版 |
| side_claims | 推論ID・成立条件となる主張ID |
| defeaters | 対象推論または成立条件・反証根拠・解決状態・残余疑念 |
| reviews | 問い・継続更新の4条件・開始日・終了日・終了理由 |

事実の訂正は旧値の取消と新値の追加として表現する。取消は対象イベントを明示し、同じイベントIDの再取得で二重計上しない。正本は履歴を保持し、指定した情報時点までの有効イベントから状態を再構成する。差分方式を採用する場合は、追加を+1、取消を-1とする重み付き差分の積分が同じ時点の全件再構成と一致することをデータ契約とする。DBSPエンジンの導入は保留し、当初は全件再構成を優先する。

結論の更新は旧版を残し、変更された成立条件と新事実を関連付ける。前提が崩れた場合と、新証拠によって支持が強まった場合を区別する。人間向けの問い別ツリーは共有グラフから生成し、別の正本を作らない。

ALFRED型の情報時点とGitによる規則の版は独立して保持する。再現には入力データの時点・規則コミット・実行パラメータを指定する。

モデル名は設計案であり、dbt実装は未着手。

## 現状

設計方針を定義した段階。データモデル、収集処理、投資判断の実装は未着手。
