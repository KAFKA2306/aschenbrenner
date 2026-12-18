---
type: Research
title: NVIDIAとメモリの比較研究
description: NVIDIAとメモリの相対判断を一次開示と価格から検討し、Symboticへ転用する。
status: draft
x-aschenbrenner-question-id: cash-before-obsolescence
x-aschenbrenner-cutoff-date: "2026-11-24"
sources:
  - id: source-1
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=113"
    title: "gwern.net"
  - id: source-2
    x-aschenbrenner-role: thesis
    x-aschenbrenner-publication-date: "2026-11-24"
    resource: "https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=90"
    title: "gwern.net"
  - id: source-3
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-17"
    resource: "https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027"
    title: "nvidianews.nvidia.com"
  - id: source-4
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-04-06"
    resource: "https://www.anthropic.com/news/google-broadcom-partnership-compute"
    title: "www.anthropic.com"
  - id: source-5
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-05-06"
    resource: "https://www.anthropic.com/news/higher-limits-spacex"
    title: "www.anthropic.com"
  - id: source-6
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-28"
    resource: "https://news.skhynix.com/en/q3-2026-business-results/"
    title: "news.skhynix.com"
  - id: source-7
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-23"
    resource: "https://investor.nvidia.com/stock-info/stock-quote-and-chart/default.aspx"
    title: "investor.nvidia.com"
  - id: source-8
    x-aschenbrenner-role: transfer
    x-aschenbrenner-publication-date: "2026-11-23"
    resource: "https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/0001837240-26-000049-index.htm"
    title: "www.sec.gov"
  - id: source-9
    x-aschenbrenner-role: transfer
    x-aschenbrenner-publication-date: "2026-11-23"
    resource: "https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm"
    title: "www.sec.gov"
  - id: source-10
    x-aschenbrenner-role: transfer
    x-aschenbrenner-publication-date: "2026-01-16"
    resource: "https://www.sec.gov/Archives/edgar/data/1837240/000119312526015381/sym-20260116.htm"
    title: "www.sec.gov"
  - id: source-11
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-16"
    resource: "https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm"
    title: "www.sec.gov"
  - id: source-12
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-11-23"
    resource: "https://www.skhynix.com/ir/UI-FR-IR02/"
    title: "SK hynix公式株価履歴（Euroland）"
---

# NVIDIAの販売増と、メモリを選ぶ判断は両立するか

**販売増とメモリ優先は両立し得る。ただし、SK hynixがNVIDIAや見送りより有利だったかは判定保留。** 2026年11月24日付のレターを、前日までに公表された資料で再構成する。レター執筆時の厳密な判断時刻は不明のため、価格は11月23日各市場の通常取引終値を比較基準とし、同時刻の価格とはみなさない。

## 著者の見立て

- [Letter 5 pp. 110–119](https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=113)[^source-1]：ASIは知的財産・人的資本・経営能力を先に陳腐化し、ロボティクス建屋が進めば物理資本の再調達原価も崩すうえ、高リターン投資が実質割引率を押し上げる。NVIDIAの短期販売は市場予想を上回っても高利益率の持続年数は市場のDCF想定より短く、短期の大幅値上げができれば株主リターンが成立し得る一方、他社比で割高な倍率を払う必要はないと論じる。
- [Letter 5 pp. 86–94, 63–65](https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=90)[^source-2]：事前学習から強化学習・エージェント推論（4Q26でラボ計算量の約87%）への移行でメモリ帯域・容量需要が急増し、増産が間に合わないため値上げ余地が大きいと見る。市場が「2027年でAI投資一巡（進歩0.3x–0.6x年）」を織り込む中、SK hynixの株価は同ファンドの2027年利益予想の約2倍（期末純資産約1倍）という試算で、直近LTAの一部には価格下限のみで上限がないと述べる。実績利益倍率でも市場合意予測でもない。

## 書簡より前の一次開示で確かめる

| 枝 | 当時確認できた事実 | そこからは言えないこと |
| --- | --- | --- |
| NVIDIAの当期の販売と現金 | [11月17日公表、10月25日終了四半期の決算](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)[^source-3]：全社売上1,158億ドル、前年同期比103%増。GAAP粗利率74.8%。全社営業CF482.53億ドルから有形・無形資産取得44.22億ドルを引くと438.31億ドル。 | 全社の単四半期値。GPU単体の現金でも、将来の市場予想超過や高採算の持続を示す値でもない。 |
| 代替チップによる利益率低下 | Anthropicは[4月6日にTPUの追加調達を発表](https://www.anthropic.com/news/google-broadcom-partnership-compute)[^source-4]。一方、[5月6日にSpaceXから計算力を確保](https://www.anthropic.com/news/higher-limits-spacex)[^source-5]し、NVIDIAも11月17日にAnthropicへのクラウド経由での自社チップ供給拡大を発表。 | 代替チップの採用とNVIDIAへの需要増は同時に起こる。調達契約だけでは稼働量、同一ワークロードの移行率、NVIDIAの実現単価は分からない。 |
| SK hynixが値上げを利益に残せるか | [10月28日公表の2026年Q3速報](https://news.skhynix.com/en/q3-2026-business-results/)[^source-6]：営業利益83.3338兆ウォン。2027～2028年生産能力の半分超に相当する長期契約を確保し、合意した価格範囲内で市況を反映する仕組みを開示。 | **数量の確保は値上がり益の取り込みを保証しない。** レターが述べる「一部契約には上限がない」と対象集合が同じか不明なので、矛盾とも裏付けとも断定しない。営業利益や期末現金は、製品別の投資後キャッシュフローではない。 |

## 何が出たら見直すか

| 成立条件 | 反証になる観測 |
| --- | --- |
| 供給不足がメモリメーカーの手取りに残る | 稼働・認定済み供給が増え、同じ製品区分の契約単価と投資後の現金創出が弱まる。数量が伸びても契約上限で上振れが顧客に流れる場合も同じ。 |
| NVIDIAの高い利益率が長続きしない | 大口顧客の代替チップ採用が進んでも、NVIDIAが高い実現価格・利益率・顧客需要を維持する。短期の販売増だけではこの条件を反証できない。 |
| メモリの短期回収が株価に織り込まれていない | 同じ価格時点・割引率・資本支出の前提で逆算すると、価格を説明するのに供給逼迫の長期化が必要になる。需要仮説が正しくても割安とは判定しない。 |

## 価格の枝はどこで止まったか

[NVIDIAの公式株価履歴](https://investor.nvidia.com/stock-info/stock-quote-and-chart/default.aspx)[^source-7]と[SK hynixの公式株価履歴](https://www.skhynix.com/ir/UI-FR-IR02/)[^source-12]で11月23日の終値を確認し、数値は[比較入力](../seeds/comparison_inputs.csv)に置く。SK hynixは発行体が掲載するEurolandの価格表で、韓国普通株000660のKRW建て「Close」列を採った。ADRやドル換算値ではない。レターの約2倍はファンド予想利益を分母にした倍率であり、市場が要求する利益はそこから特定できない。

[SK hynixの11月16日提出の6-K（pp. 3–4、47）](https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm)[^source-11]は、11月5日の自己株式23,693,272株の消却後、発行済み株式が706,799,093株になったと報告している。これは自己株式控除前の発行済み株式数。別掲の711,116,596株は9月30日時点の自己株式控除後の数で、比較日の株式数には使わない。

- **不足**：比較日時点の自己株式控除後の株式数、KRW建て（SK hynix）とUSD建て（NVIDIA）を同一通貨・同一実質割引率へ揃える比較時点為替・基準価値、独立した将来キャッシュフローの範囲、製品別の価格・契約条件（[relative_decision](../models/marts/relative_decision.sql) は通貨一致を必須とするため、現状の異通貨入力のままでは比較不能として `hold` となる）。NVIDIAの当期連結CFから単一の長期成長率を逆算することもできない。
- **次に見る資料**：比較日までに公開された両社の自己株式・発行株式数・資本支出の開示、為替レート、メモリ製品別の価格・投資回収に関する公式資料。
- **判断を動かす条件**：終値を起点に通貨・割引率と投資負担を同じ基準で固定し、両社それぞれの価格と整合する高採算期間の範囲を求める。メモリが短期回収だけで価格に届き、NVIDIAが高採算の長期継続を必要とし、その条件が契約・供給能力とも整合するときに、メモリ優位を支持できる。届かなければ優位を付けず、見送りを比較先に残す。

## 倉庫ロボットで同じ問いを試す

Letter 5（IId, pp. 106–109）は「ロボティクスはハードウェアではなくソフトウェア（汎用物理知能）の問題」であり、任意のハードへ汎用モデルを載せられれば数億〜数十億台規模のロボット建屋が始まると論じる。一方、倉庫自動化インテグレータのSymboticでは「ロボットが賢くなる」から「株主に現金が残る」までの間に、現地導入の手間と顧客の支払条件がある（かつ汎用モデルの普及は固有の統合ソフトウェア優位を侵食し得る）。[2026年9月26日終了年度の10-K（11月23日提出）](https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/0001837240-26-000049-index.htm)[^source-8] の [Item 7](https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm)[^source-9] では、導入中のシステムは50→84、保守契約下の稼働済みシステムは48→59。全社営業CFは8億6,690万ドルから6億8,020万ドルへ減った。当期の運転資本の内訳には、顧客からの入金に伴う繰延収益4億9,880万ドルのプラス寄与がある。この額を全社営業CFから引いても稼働後の拠点CFにはならない。

**「稼働済み」が示すのは仮受入まで。** [10-Kの定義と支払条件](https://ir.symbotic.com/static-files/84f81582-e836-4c1c-8e21-b9cfc9f21065#page=52)[^source-9]では、稼働済み（Operational）は仮受入に達した状態を指す。一方、システム代金の支払条件は契約開始から最終受入までの各節目に分かれる。稼働済みの件数を、最終受入や代金回収が済んだ件数としては扱わない。

## 同じ顧客でも契約条件を揃える

[Symboticの2026年1月委任状（p. 54）](https://www.sec.gov/Archives/edgar/data/1837240/000119312526015381/sym-20260116.htm)[^source-10]によると、Walmartの米国契約では、導入費に所定の利益額を加えて支払う（一部は費用上限あり）。仮受入後の保守料は最低15年分の契約だが、運用受託料は初期4拠点と、後続の依頼がある場合で条件が異なる。これは契約上の支払条件で、実入金の確認ではない。

**比較する条件**：同じ顧客でも、費用上限・運用受託の有無・複雑さ・受入段階を揃える。費用実額に所定利益を加える契約では、工数が減っても請求額が下がるだけで、導入利益が増えないことがある。初期拠点の運用収入も、後続にそのまま見込まない。

**判定保留**：比較できる拠点別工数と入出金は未確認。次の10-Q・10-Kで、工数と、実入金から稼働後の維持費・投資を引いた現金を同条件で確認する。両方が改善すれば、導入側に利益が残る仮説を支持する。

[^source-1]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=113
[^source-2]: https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf#page=90
[^source-3]: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
[^source-4]: https://www.anthropic.com/news/google-broadcom-partnership-compute
[^source-5]: https://www.anthropic.com/news/higher-limits-spacex
[^source-6]: https://news.skhynix.com/en/q3-2026-business-results/
[^source-7]: https://investor.nvidia.com/stock-info/stock-quote-and-chart/default.aspx
[^source-8]: https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/0001837240-26-000049-index.htm
[^source-9]: https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm
[^source-10]: https://www.sec.gov/Archives/edgar/data/1837240/000119312526015381/sym-20260116.htm
[^source-11]: https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm
[^source-12]: https://www.skhynix.com/ir/UI-FR-IR02/
