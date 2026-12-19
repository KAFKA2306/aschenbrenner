<!--
テーマブリーフの雛形。原典の外の次テーマを受け入れるときに使う。
このファイルは templates/ にあり lint の対象外。コピー先を research/themes/<theme_id>.md にする。
置き換えたら research/ 配下の他のノートと同じく OKF frontmatter の lint（HTTPS sources、evidence の公表日 < 判断時点、cutoff 日）を受ける。
手順の正本: contract.md#原典の外の次テーマの受け入れ

追加チェックリスト（コードやテストの書き換えは不要）:
1. このファイルを research/themes/<theme_id>.md にコピーし、frontmatter と本文を埋める。
   - type: ThesisReview / id: <theme_id>（themes.csv の theme_id と一致）
   - x-aschenbrenner-cutoff-date: 判断時点。evidence の公表日は判断時点より前にする。
   - sources: 少なくとも1件の evidence（x-aschenbrenner-role: evidence）を https URL で置く。
2. seeds/themes.csv に1行追加する（theme_id、name、rank は1から連続、正直な status、decision_cutoff はこのノートの cutoff と一致、research_note は research/themes/<theme_id>.md）。
3. seeds/theme_distribution.csv に1行追加する（次の1単位を利益が出る状態で動かす機能、顧客が払う成果指標、無料配布の担い手、無料配布の経路、残る堀、証拠状態、次の一次資料）。
4. seeds/theme_stack_roles.csv に beneficiary / payer / substitute / commoditized の4役割をすべて追加する。
5. seeds/theme_observables.csv に1件以上（観測・なぜ重要か・確認条件・反証条件・証拠状態・次の一次資料・確認時期）。
6. seeds/theme_falsifiers.csv に1件以上の未発動（open）の反証条件を、同じテーマの観測にリンクして追加する。
7. seeds/theme_knowledge_links.csv に実在する補助層（causal_hypotheses / constraint_nodes / hypothesis_applications）へのリンクを1件以上追加する。実在する接続がなければ、出典のある補助層の行を先に追加し、存在しないIDを捏造しない。
8. seeds/theme_bet_links.csv で既存の ASI bet クレーム（asi_bet_claims.csv）に接続する。新しいクレームが必要なら asi_bet_claims.csv と asi_bet_falsifiers.csv に契約どおり追加する。
9. mise run check を実行する。lint・render --check・dbt が生成物と不変条件を検証する。
-->

---
type: ThesisReview
id: <theme-id>
title: "<テーマ名>：<誰から誰へ何が移るか>"
description: "<大きな変化・因果・利益移動・観測/反証・未確認を一行で>"
status: draft
x-aschenbrenner-cutoff-date: "YYYY-MM-DD"
sources:
  - id: source-1
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "YYYY-MM-DD"
    resource: "https://<original-thesis-source>"
    title: "<出発点の原典・論考>"
  - id: source-2
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "YYYY-MM-DD"
    resource: "https://<primary-source>"
    title: "<確認済みの一次資料。公表日は判断時点より前>"
---

# <テーマ名>

**結論（YYYY-MM-DD 時点）：調査優先度はN位、テーマ状態は「本命」「有力」「探索」のいずれか。** 何が確認済みの一次事実で、何が原典・外部論考の主張で、何が本リポジトリの推論で、何が未確認かを最初に分ける。個別企業はテーマ確認後に9軸で検証する（ここは買いリストではない）。

**賭ける機能**：次の1単位を利益が出る状態で動かすために何が足りなくなり、顧客はどの成果指標に払うか（ベンチマーク点数ではなく現場の成果指標で書く）。数値は未確認なら観測指標として書く。

判断時点は YYYY-MM-DD、一次証拠はその前日までに公表されたものに限る。

## 1. 何が変わるのか

- 大きな変化を1〜3点で書く。出典の章・ページを添え、原典の予測を確認済み事実として書かない。

## 2. 因果メカニズムと利益の移動

| 役割 | 誰・何が該当するか | 根拠と状態（確認済み一次 / 一部確認 / 原典の主張 / 推論 / 未確認） |
| --- | --- | --- |
| **受益** | 誰が受け取るか | 根拠 |
| **支払う側** | 誰が払うか | 根拠 |
| **代替** | 何が代替するか | 根拠 |
| **コモディティ化** | 何が陳腐化・コモディティ化するか | 根拠 |

## 3. 成立条件と先行観測

| 観測 | 確認できれば（支持・確認方向） | 反証・逆転（テーマ縮小） | 証拠状態 | 一次資料・時期 |
| --- | --- | --- | --- | --- |
| 観測1 | 確認条件 | 反証条件 | 未確認など | 次の一次資料と確認時期 |

**判断を動かす条件**：テーマ状態・順位を上げる条件、下げる条件、個別企業評価へ進む条件を書く。未確認・一部確認・間接を確認済み・支持・買いに昇格させない。

## 4. 無料配布と価値捕捉（解いても誰がタダで配れるか）

| 項目 | 内容 |
| --- | --- |
| 次の1単位を利益が出る状態で動かす機能 | 何が足りなくなるか |
| 誰が払い、何を測って払うか | 顧客が測る成果指標と支払い |
| 無料配布の担い手 | 標準機能・同梱・オープン化・抱き合わせ・規制で配れる側 |
| 無料配布の経路 | 標準機能 / OEM同梱 / オープンウェイト / クラウド抱き合わせ / 固定価格・規制 など |
| 残る堀 | 顧客チャネル・稼働fleet・現場データ・安全認証・供給制約のどこか |
| 証拠状態 | 確認済み一次 / 一部確認 / 原典の主張 / 推論 / 未確認 |
| 次の一次資料 | 無料配布と残る堀を確かめる一次資料 |

機能が解けたことを売り手の粗利・更新単価と同一視しない。無料配布を免れる堀を証拠なしに断定しない。

## 5. 既知・織り込み・未確認

- **確認済み一次事実**：出典の数値・契約条件。
- **原典・外部論考の主張**：章・ページと主張。事実と混同しない。
- **本リポジトリの推論**：因果・役割・順位・観測条件。反証の対象。
- **市場の織り込み**：日付付きの比較をしていなければ「未確認」と書く。
- **未確認**：不足資料と次の一次資料を添える。

## 6. 次の一次資料

1. 次に読む公開一次資料と確認したい項目。
2. 確認時期・開示予定（未確認なら日付を捏造しない）。

## ASIへのハードベットとの接続

[ASIへのハードベット](../asi-hard-bet.md) のどのクレーム（`asi_bet_claims.csv` の claim_id）に接続するか、研究の流れ（拾う → テーマ化 → 反証可能 → 順位 → 企業で検証 → 更新）のどこを担うかを書く。テーマの順位は賭けから自動決定せず、`seeds/themes.csv` の調査優先度とこのブリーフの一次証拠で決める。

構造化ビューは [generated/theme-<theme-id>.md](../../generated/theme-<theme-id>.md)、賭けの構造化は [generated/asi-hard-bet.md](../../generated/asi-hard-bet.md)。

## 関連ノート

- [Big Theme Radar](../big-themes.md)
- [ASIへのハードベット](../asi-hard-bet.md)
- 他のテーマブリーフ · 補助層の制約ノード · 関連研究
- [MISSION](../../MISSION.md) · [BIBLES](../../BIBLES.md) · [テーマ契約と9軸の補助契約](../../contract.md)

[^source-1]: https://<original-thesis-source>
[^source-2]: https://<primary-source>
