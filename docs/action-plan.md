# 実行順

## 自動確認

`mise run check` で Lean・研究 lint・生成差分・dbt を確認する。`mise run ctx -- map` は構造化知識の種類と件数、`mise run ctx -- actions --limit 5` は次に読む候補を返す。`mise run upstream-issues` は欠測のドライランであり、外部起票には使わない。

## 一次開示待ち

- #5 Letter 5: HBM/電力/現金回収の主張ごとに一次開示と `as_of` を照合し、再現可能な判断記録を完成する。
- #8 ASI: claims の観測・反証を新しい一次証拠で更新する。
- #9 ロボット: BOMの採用型番、合格品能力、納期、価格、拠点別導入工数・介入時間・受入後現金を確認する。
- #10 原典外テーマ: 技術変化から制約・利益移動・反証可能な観測を示せる候補だけ受け入れる。

## 上流欠測

`seeds/upstream_data_gaps.csv` の登録内容を `mise run upstream-issues` で確認し、必要な不足項目を `semiconductor-earnings-model` のデータ契約へ返す。`--apply` は実行しない。

## 人の判断

#6 は訂正・取消・欠損・未来情報と正例の判定挙動を監査する。#7 は同じ境界を Symbotic の一次資料へ移植する。#5〜#10 は一次開示の完了条件が満たされるまで open のまま維持する。
