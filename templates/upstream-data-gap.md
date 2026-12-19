<!-- aschenbrenner-upstream-gap: {{gap_id}} -->
## 依頼元
- aschenbrenner のテーマ: `{{theme_id}}`
- 観測: `{{observable_id}}`
- これは aschenbrenner が気になる欠測データの依頼である。データ取得・実装・検証はこのリポジトリ（`{{upstream_repo}}`）で行い、aschenbrenner 側は解決しない。

## 欠けている観測
{{missing_observation}}

## なぜ要るか（判定を動かす条件）
{{why_needed}}

## いま観測できていること・欠測の確認
{{current_observation}}

- 欠測確認日: {{observed_at}}
- 確認した公開データ・根拠: {{evidence_url}}

## 期待する上流の出力
{{requested_output}}

## 完了条件
{{acceptance_checklist}}

## 境界
- 数値・契約条件・能力は一次開示で確認できた範囲だけを収録し、推測・代理指標・他社値で補わない。
- 観測がないこと（missing）と、一次資料を確認した結果の非開示（not_disclosed）を区別し、理由と出典箇所を残す。
- 既存の取得・正規化・Gold 公開経路と台帳を使い、別台帳・別計算・重複コピーを作らない。
- 事実ID（record_id 等）、対象期間、公表日、出典URL・該当箇所、単位、通貨、定義、実績/計画の別を保持する。
- 上流の dbt build・テスト・公開 read-back を通す。情報締切より後の情報を混ぜない。

## 関連
{{related_section}}
- 上流のデータ契約・出典方針: https://github.com/KAFKA2306/semiconductor-earnings-model/blob/main/docs/data-sources.md
