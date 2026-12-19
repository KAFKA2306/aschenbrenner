# BIBLES

## 出発点の原典

- [Leopold Aschenbrenner — Situational Awareness LP Letter 5 (Q3 2026, 2026-11-24, 167 pp.)](https://gwern.net/doc/ai/scaling/economics/2026-11-24-leopoldaschenbrenner-situationalawareness-lpletter-5-q32026.pdf)
- [Leopold Aschenbrenner — Situational Awareness: The Decade Ahead (2024-06-06, 165 pp.)](https://situational-awareness.ai/wp-content/uploads/2024/06/situationalawareness.pdf)（公開サイト: [situational-awareness.ai](https://situational-awareness.ai/)）

上記2点の原典本文を直接取得・照合し、ASI へのハードベットを読み解く出発点のレンズと訓練教材とする。因果鎖と比較方法を抽出し、原典の予測（自己加速する進歩、物理 RSI、ASI による陳腐化・ボトルネック）は確認済み事実ではなく検証対象の主張として扱う。原典の外の技術変化や独自仮説も同じ手順で扱い、個別予測や銘柄判断は独立に反証する。なお LP Letters 1–4 は独立した公開アーカイブが確認できず、Letter 5 本文中の引用・要約の範囲でのみ参照可能である。

ASI へのハードベットの構造化された主張・観測・反証条件は [ASIへのハードベット（構造化）](generated/asi-hard-bet.md) と [研究ノート](research/asi-hard-bet.md)、テーマとの接続は [Big Theme Radar](research/big-themes.md) にある。

### 原典から抽出した中核因果鎖と限界

| 論点 | 原典の記述・論理（照合済み） | 本リポジトリでの扱いと検証境界 |
| --- | --- | --- |
| 2ループのRSIと進歩速度 | 2024論考は物理計算量（約0.5 OOM/年）＋アルゴリズム効率（約0.5 OOM/年）＋unhobbling で2027年AGI到達を予測。Letter 5（Ia, pp. 10–31; IIc, p. 101）は、AIによるR&D自動化で2027年にアルゴリズム進歩が約1.5 OOM/年へ加速（合計約2.0 OOM/年＝「1年で3年分」、範囲2–6年）し、2028年以降はチップ設計・ロボ建屋による物理RSI（第2ループ）へ波及すると主張。 | `ai_scaling_regimes.csv` で低速（市場織り込み並み）・ペーシング・RSI加速の複数レジームとして表現し、単一シナリオの予測を真理として埋め込まない。 |
| HPMAと内製先行・強化学習シフト | Letter 5（Ib–Ic, pp. 32–53; IIb Fig. 47, p. 89）は、同期的な「仮想インターン」から非同期多エージェント群（HPMA）への移行、普及より集中利用（intensification：ラボ内利用がopex過半・Claude利用の1/3超 vs Fortune 500は<0.1%）、および事前学習から事後学習・RL・推論への計算量シフト（4Q26でフロンティアラボ計算量の約87%）を根拠に置く。 | 需要原単位とRL/推論比率の仮説入力として扱い、企業全体の売上増へ直結させず契約・単価で検証する。 |
| ペーシングと全面停止の非対称性 | Letter 5（Id–Ie, pp. 54–68）は、自律エージェント事故等による安全ペーシング（進歩約2xへの減速）と全面停止テールリスク（約10%）、および市場価格が織り込む「0.3x–0.6x年」の極端な弱気（メモリ株が2027年予想利益約1x・DCが既契約価値約1.0–1.2x）との非対称性を対比する。 | 市場価格からの逆算（Expectations Investing）は企業検証の補助層の正本とし、優位期間の仮定なしで成長率と期間を同時に逆算しない。 |
| ボトルネック連鎖と供給曲線上の代替 | Letter 5（II, pp. 69–105; Appendix A, pp. 149–156）は、下流企業より上流の技術律速を先読みし、高騰・長期納期で詰まれば供給曲線上の代替へ移る連鎖を示す（HBM/DRAM不足→NAND/HBF・光スケールアップ接続、ガスタービン3年超固定価格枠売り切れ→燃料電池への代替、固定長期契約→変動価格スポット計算量 `$/kWh`）。 | `constraint_nodes` と `entity_constraints`（`beneficiary`/`payer`/`substitute`）および価格機構（`market_spot`/`capped_range`/`cost_plus`/`fixed_price`）で表現し、固定価格契約による上振れ遮断も区別する。 |
| フロンティア更新優位とASIによる陳腐化 | Letter 5（IIa, pp. 71–85; IIe, pp. 110–121）は、直近6か月のモデルが売上の8割超を生むラボ層を「航空会社ではなくジェットエンジン」とみなす一方、ASIは知的財産・人的資本・経営能力・物理資本（ロボット建屋後）の4柱を陳腐化し、実質割引率を押し上げると論じる。したがって「陳腐化前の短期キャッシュ回収（abbreviated DCF）」を投資基準とする。 | 企業検証の補助層の `valuation_gap.sql` で `effective_months = min(supply, erosion, contract)` 上限と撤退後残存費用・同一通貨・同一割引率を強制し、優位終了後の超過利益を計上しない。 |
| 運用リスクと本書の境界 | Letter 5（III, pp. 122–146）は2026年7月の67%ドローダウンから無レバレッジ・ショート停止・二線リスク管理への転換を記す。 | 資金配分・レバレッジ・執行は `MISSION.md` に従い本リポジトリの責務外（テーマ発見と企業検証の判定層に徹する）。 |

## 補助原典

| 原典 | 借りるものと限界 |
| --- | --- |
| [Expectations Investing — Mauboussin & Rappaport](https://www.expectationsinvesting.com/) | 現在価格を出発点に期待を逆算する。価格だけで複数の前提は識別できない。 |
| [A New Interpretation of Information Rate — Kelly, 1956](https://www.princeton.edu/~wbialek/rome/refs/kelly_56.pdf) | 反復する賭けにおける対数成長率。全額賭けの議論を制約付きの実市場に一般化しない。保守的な配分と下落制約は本プロジェクトの別判断。 |
| [Strictly Proper Scoring Rules, Prediction, and Estimation — Gneiting & Raftery, 2007](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) | 事前の確率予測を同じ対象・期限の基準予測と比較する。スコア単独を較正の証明や売買損益とみなさない。 |
| [ClaimFlow](https://aclanthology.org/2026.emnlp-main.67/) | 主張間の5関係。関係ラベルを証明や信頼度の代用としない。 |
| [Confidence in Assurance 2.0 Cases](https://arxiv.org/html/2409.10665) | 推論の成立条件、反証要因、残余疑念。 |
| [FRED Real-Time Periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html) | データの版と当時知られていた時点を保持する。実行規則の版管理は別。 |
| [DBSP](https://mihaibudiu.github.io/work/budiu-vldb23.pdf) | 訂正・取消を含む差分の意味論の参照原典。現行構成では未採用。 |
| [Cochrane Handbook Chapter 21](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21) | 継続追跡の開始・終了条件。 |
