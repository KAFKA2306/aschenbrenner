# テーマ発見（主層）と9軸企業検証（補助層）の入力・出力契約

## ビッグテーマ契約（主層）

研究の主単位はビッグテーマである。中心地平は AGI の先の ASI であり、テーマは ASI が何を希少にし、利益を誰から誰へ移し、何を陳腐化させるかという方向仮説から立てる。技術の大きな変化から、利益が誰から誰へ移るかをスタック役割で追い、確認・反証の観測条件と次の一次資料までを残す。テーマは Letter 5 の外の技術変化・独自仮説からも立て、特定テーマの件数や順位は契約・コード・テストに固定しない。ASI への賭けは検証前の方向仮説であり、確認済み事実として扱わない。企業と9軸はテーマ確認後の補助層であり、テーマを飛ばして企業を先に並べない。

| 段 | 入力 | 出力 | 停止条件 |
| --- | --- | --- | --- |
| 大きな変化 | 公開一次資料・技術変化・独自仮説・Letter 5 / 2024年原典（出発点のレンズ）・既存テーマ研究 | テーマID・順位・状態・大きな変化・判断時点（`themes.csv`） | 原典の主張や ASI への方向仮説を確認済み事実と混同する / 判断時点より後の情報を混ぜる / 用途の曖昧な監視を足す / テーマの件数や順位をコード・テストに固定する |
| 因果メカニズム | 大きな変化・既存仮説・制約ノード | テーマの因果仮説と補助層への接続（`theme_knowledge_links.csv`） | 因果枝が対象に当てはまらない / 出典のないメカニズムを断定する |
| スタック別の利益移動 | スタック層・役割（受益・支払う側・代替・コモディティ化） | 層ごとの役割・メカニズム・証拠状態（`theme_stack_roles.csv`） | 受益の裏付けなしに「支持」「買い」や確認済みテーマと表示する / 役割を混同する |
| 観測・確認/反証条件 | 一次資料候補・反証条件・既存制約 | 観測・確認条件・反証条件・次の一次資料と時期（`theme_observables.csv`）、テーマ反証条件（`theme_falsifiers.csv`） | 確認条件か反証条件が空 / 観測不能を確認済み扱いする / 日付未確認を捏造する |
| 証拠状態と未知 | 判断時点までの一次開示・原典の主張・推論 | 証拠状態（`confirmed_primary` / `partial_primary` / `indirect_primary` / `external_claim` / `inference` / `unconfirmed`）と未確認の明示（`theme_observable_status` / `theme_readiness`） | 未確認・一部確認・間接証拠を `confirmed_primary` に昇格する / 証拠なしにテーマ状態を `確認済み` にする |
| 次の一次資料と更新 | 次の開示・次回検証トリガー | 次の一次資料・確認時期・見直しトリガー、`theme_radar` の順位とギャップ | 新しい証拠がない再実行で順位や判断を書き換える / 4条件を欠く問いを閉じずに残す |

### テーマ層の不変条件

- テーマIDは一意、順位は1から連続し、状態は `本命` / `有力` / `探索`（調査優先度と検証段階）、`確認済み` / `反証` / `終了`（証拠による確定）のいずれか。テーマの件数と特定テーマの順位は固定せず、証拠と調査優先度で追加・再順位する。
- 各テーマは受益・支払う側・代替・コモディティ化の4役割、1件以上の観測条件、1件以上の未発動反証条件、補助層へのリンクを持つ。
- `確認済み` は、直接の一次証拠の観測が1件以上あり、スタック役割に一次確認または一部確認がある場合だけ許す。満たさない場合はテストで失敗する。
- 順位は調査優先度であり投資確信度ではない。未確認・推論・原典主張だけのテーマに `supported` / `buy` の判定を与えない。ASI への賭けを理由に未確認を確認済みへ昇格させず、個別テーマの状態・順位・企業判定を証拠なしに固定しない。
- 構造化テーマの正本は `seeds/themes.csv` と `seeds/theme_*.csv`、計算は `models/marts/theme_*.sql`、表示は `generated/theme-*.md`。生成物は手編集しない。`generated/index.md` は ASIへのハードベット → テーマ → 補助層の順に並べる。

## ASIへのハードベット層の契約と不変条件

MISSION の中心地平（ASIへのハードベット）は、散文だけでなく構造化された方向仮説層として `seeds/asi_bet*.csv` と `seeds/theme_bet_links.csv` に置く。賭けは検証前の方向仮説であり、テーマの順位・状態・企業判定を証拠なしに固定しない。

| 入力 | 出力 | 停止条件 |
| --- | --- | --- |
| `asi_bet.csv`（bet_id・statement・status・decision_cutoff・source_anchors・what_would_refute・next_review_trigger・research_note） | `asi_bet_readiness` / `generated/asi-hard-bet.md` | 到来時期・確率を確認済み事実として書く / 判断時点より後を混ぜる / 特定のテーマ順位を賭けから自動決定する / 研究ノートの cutoff と判断時点が不一致 |
| `asi_bet_claims.csv`（claim_id・bet_id・label・claim・evidence_status・supporting_observations・falsify_condition・next_primary_source・next_check） | `asi_bet_claim_status` / クレーム別の証拠状態・反証・次の一次資料 | 支持観測か反証条件か次の資料・時期が空 / 出典のない確率・到来日 / 未確認・推論・原典主張を確認済みへ昇格 |
| `asi_bet_falsifiers.csv`（falsifier_id・bet_id・linked_claim_id・falsifier・falsifier_status・evidence_status） | 開いている反証条件の件数・状態 | クレームに反証条件がない / 状態が open・triggered・cleared 以外 / 別betのクレームにリンク |
| `theme_bet_links.csv`（link_id・theme_id・bet_id・claim_id・relation） | テーマと賭けクレームの接続 | 存在しないテーマ・bet・クレームへの参照 / betとclaimの不整合 / 同一リンクの重複 / テーマに接続がない |

### ASIハードベット層の不変条件

- bet_id・claim_id・falsifier_id・link_id は一意。クレームは必ず既存 bet に属し、反証条件は同じ bet のクレームにリンクする。`theme_bet_links` は既存テーマ・bet・クレームを参照し、クレームの bet_id と一致する。全テーマは少なくとも1件の `theme_bet_links` を持つ。
- 全クレームは支持・観測、反証条件、次の一次資料、確認時期を持ち、少なくとも1件の反証条件（`asi_bet_falsifiers`）がリンクする。各 bet は少なくとも1件のクレームと1件以上の未発動反証条件を持つ。
- 状態は `方向仮説・未検証` / `有力・未確認` / `確認済み` / `反証` / `終了` のいずれか。`確認済み` は、直接の一次証拠（`confirmed_primary`）のクレームが1件以上あり、かつ反証条件が1件以上ある場合だけ許す。満たさなければ `has_status_evidence_conflict` でテストが失敗する。
- 到来時期・確率の列を持たず、確認済み事実として扱わない。外部数値（%・確率）を書く場合は Letter 5 / 原典 / 一次開示の出典を同じ行に明示する。`next_check` に ISO 日付の到来日を固定しない。
- テーマの順位・状態は `seeds/themes.csv` と各テーマの観測・反証条件で決める。ASIへの賭けは探索の方向を定める上位仮説であり、賭けへのリンク件数や bet の状態からテーマの順位・状態を自動計算しない。未確認・推論・原典主張だけのテーマ・クレームに supported / buy の判定を与えない。
- 正本は seeds、計算は `models/marts/asi_bet_readiness.sql` / `asi_bet_claim_status.sql`、表示は `generated/asi-hard-bet.md`。生成物は手編集しない。`generated/index.md` は ASIへのハードベット → テーマ（主層） → 原典外テーマの受け入れ口 → 補助層の順に並べる。

## 原典の外の次テーマの受け入れ

MISSION の狩るテーマは Letter 5 の外へ開かれている。第六の候補を根拠なく捏造して件数を増やさず、新しい変化が一次資料から立ち上がったときに、コード変更なしで同じスキーマへ追加できる受け入れ口を [templates/theme-brief.md](templates/theme-brief.md) に置く。

1. `templates/theme-brief.md` を `research/themes/<theme_id>.md` に複製し、OKF frontmatter（type: ThesisReview、id、x-aschenbrenner-cutoff-date、HTTPS の sources と evidence の公表日）と本文（大きな変化 → 因果 → スタック別利益移動 → 観測・反証 → 既知・織り込み・未確認 → 次の一次資料 → ASIへのハードベットとの接続）を埋める。証拠の公表日は判断時点より前にする。
2. `seeds/themes.csv` に一意な theme_id と連続した rank・正直な status・判断時点（研究ノートの cutoff と一致）・research_note を追加する。
3. `seeds/theme_stack_roles.csv` に beneficiary / payer / substitute / commoditized の4役割、`theme_observables.csv` に確認条件・反証条件・次の一次資料と時期、`theme_falsifiers.csv` に未発動の反証条件（同一テーマの観測にリンク）、`theme_knowledge_links.csv` に実在する補助層の仮説・制約ノード・適用例へのリンクを追加する。実在する接続がなければ、出典のある補助層の行を先に追加し、存在しない ID を捏造しない。
4. `seeds/theme_bet_links.csv` で既存の ASI bet クレームに接続する。新しいクレームが必要なら `asi_bet_claims.csv` と `asi_bet_falsifiers.csv` に同じ契約で追加する。
5. `mise run check` を実行する。lint・render --check・dbt が件数や特定テーマを固定せず検証し、`generated/theme-<theme_id>.md`、`generated/theme-radar.md`、`generated/index.md` が生成される。コードやテストの書き換えは不要。確認できた範囲で、別の人・別の産業が同じ手順を使えるかも確かめる。

## 9軸の入力・出力契約（企業検証の補助層）

テーマを確認した後に、個別企業がそのテーマの利益移動を受け取れるかを9軸で検証する。未実装の軸は未検証とし、計算済みと表示しない。テーマ未確認のまま企業の評価余裕を買いや優位の判定に使わない。

| 軸 | 入力 | 出力 | 停止条件 |
| --- | --- | --- | --- |
| AI進歩 | 外部主張・複数シナリオ | 能力・単価曲線 | 実績との混同 |
| 需要 | 曲線・原単位 | 物理需要 | 単位・範囲不一致 |
| 供給 | 能力・投資・リードタイム | 需給差・追いつき月 | 制約根拠なし |
| 捕捉 | 契約・代替・価格 | 企業取り分 | 捕獲率の根拠なし |
| 寿命 | 供給・侵食・契約 | 優位期間上限 | 未知の上限を無限扱い |
| 回収 | 月次FCFE・前受け・投資 | 割引後超過CF | 欠損・二重計上 |
| 織り込み | 時価総額・基準価値 | 必要超過CF現在価値 | 時点・評価基準不一致 |
| 比較 | 共通シナリオ・割引率 | 投資額当たり余裕 | 欠損・非正の余裕 |
| 反証 | 独立証拠・分離fixture | 破綻する枝 | 自動反転 |

## 証拠グラフと継続追跡の契約

| 要素 | 記録単位 | 不変条件 |
| --- | --- | --- |
| 事実イベント | 論理イベントID・操作（observation/correction/cancellation）・`valid_time`・`known_time`・版・`scenario`・極性（`support/extend/qualify/refute/background`） | 背景情報を支持証拠とみなさず、取消は対象イベントを明示して二重計上しない |
| 成立条件・反証要因 | 仮説ID・適用ID・問いID・成立条件（side-claim）・反証条件（defeater）・状態（`open/triggered_refuted/resolved_cleared`）・残余疑念 | 反証確定時は `refuted` へ遷移し、対立候補を自動反転しない |
| 継続追跡（reviews） | 問いID・4条件（影響・未確定・新証拠見込・更新可否）・状態（`active/closed`）・開始日・終了日・終了理由 | 4条件を欠く問いは閉じ、履歴と事実は消さずに残す |
| テーマ観測・反証条件 | テーマID・観測ID・確認条件・反証条件・証拠状態・次の一次資料と時期・反証状態（`open/triggered/cleared`） | 未確認・一部確認・間接を明示し、一次証拠なしに確認済み・支持・買いへ昇格させない |
| ASIへのハードベット | bet_id・クレームID・証拠状態・支持観測・反証条件・次の一次資料と時期・`theme_bet_links` | 方向仮説・未検証を確認済み事実と混同せず、到来日・確率を捏造せず、直接の一次証拠なしに確認済みへ上げず、テーマ順位を自動決定しない |

定量の正本はdbt。証拠は公表時点と対象期間を持つ。未実装の軸は未検証とし、計算済みと表示しない。
