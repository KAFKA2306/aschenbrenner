---
type: ThesisReview
id: agent-commerce-gateways
title: "AI購買の入口と取引手数料"
description: "AIが比較と注文を担うとき、純増需要と仲介者の取り分が生じるかを検証する。"
status: draft
x-aschenbrenner-cutoff-date: "2026-12-19"
sources:
  - id: source-1
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-01-11"
    resource: "https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/"
    title: "Google による UCP と Direct Offers の発表"
  - id: source-2
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-15"
    resource: "https://blog.google/products-and-platforms/products/shopping/universal-cart-launch/"
    title: "Google Universal Cart の米国展開"
  - id: source-3
    x-aschenbrenner-role: evidence
    x-aschenbrenner-publication-date: "2026-10-20"
    resource: "https://investor.visa.com/news/news-details/Visa-BILL-and-Billtrust-Launch-First-Live-Pilot-for-Trusted-AI-Agent-Payments-Between-Buyer-and-Supplier-Platforms/default.aspx"
    title: "Visa・BILL・Billtrust の承認済み請求書決済試験"
---

# AI購買の入口と取引手数料

**2026-12-19 時点で調査順位6位、状態は「探索」。** 小売・広告・決済まで波及し得る。一次資料で確認できる範囲は提供開始と試験稼働で、純増需要と利益移動は未確認。実運用の採算が見えるまで既存テーマを優先する。市場の織り込みは未確認。

Google は1月の発表でオープン仕様 UCP と AI Mode 内の広告試験を公表した。10月の Universal Cart 発表の「The cart for all your shopping」では、米国展開、Google 面内と加盟店側の二つの購入経路、加盟店が販売主体であることを明示した。[^source-1][^source-2]

Visa 等は、承認済み請求書について B2B の参加企業間で試験取引が稼働していると公表した。小売における推薦効果と取引単価は別途観測が必要。[^source-3]

## 利益はどこへ移るか

AIが商品比較と注文の入口を担うと、純増需要を送れる推薦面に加盟店の販促予算が移る可能性がある。次の1注文を利益が出る状態で成立させるには、正確な在庫・価格と、決済後の返品・責任分担まで処理できることが要る。加盟店が払う成果は、既存注文の移動を除いた返品控除後の純増注文。獲得費用は広告・成約料・値引き・運用費を含め、同期間・同商品群で既存販路と比較する。

受益候補は推薦面と取引基盤。支払う側は加盟店。直販と複数購買面への接続が代替になる。検索・ウォレット・EC基盤が標準仕様を既存プランに同梱すれば接続自体はコモディティ化し得る。取り分が残る候補は購買意図が集まる推薦面と、他で再現しにくい品揃え・返品対応。

## 判定を変える観測

- **上げる条件**。独立した複数加盟店で純増注文が正で、全費用込みの獲得費用が既存販路以内。推薦面への実現単価が維持され、同条件の代替へ注文を移せない理由が契約や実績に現れる。
- **下げる条件**。既存注文の付け替えで説明できる、手数料や返品込みで採算が悪い、または複数接続と同梱で推薦面への追加課金が消える。最後の条件は、普及しても利益は移らないという対立仮説を支持する。
- **次に読む資料**。次の四半期・通期開示で参加加盟店の注文増分と費用を確認する。購買面とEC基盤の次の料金・規約改定で加盟店負担と複数接続の条件を照合する。

ASI の方向仮説との接点は、商品検索と注文接続が広く使えるようになったとき、需要へのアクセスに新しい希少性が生じるかという問い。 [構造化レーダー](../../generated/theme-radar.md)

[^source-1]: https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/
[^source-2]: https://blog.google/products-and-platforms/products/shopping/universal-cart-launch/
[^source-3]: https://investor.visa.com/news/news-details/Visa-BILL-and-Billtrust-Launch-First-Live-Pilot-for-Trusted-AI-Agent-Payments-Between-Buyer-and-Supplier-Platforms/default.aspx
