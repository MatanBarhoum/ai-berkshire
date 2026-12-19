# Copart, Inc. (NASDAQ: CPRT) — Investment Research Report (Four-Master Framework, Refreshed)

**Framework:** Warren Buffett · Charlie Munger · Duan Yongping · Li Lu
**Report date / data cutoff:** December 18, 2026 (`date` run on 2026-12-18). The December 18 US session had not closed when this report was written, so the price reference is the **December 17, 2026 close: $32.57** (StockAnalysis, Fidelity, StatMuse agree).
**Latest filings:** FY2026 Form 10-K (fiscal year ended July 31, 2026) · Q1 FY2027 Form 10-Q (quarter ended October 31, 2026; filed December 9, 2026; cover-page shares **872,262,440** as of December 8, 2026) · 2026 DEF 14A.
**Currency:** USD throughout. Fiscal year ends July 31.
**Companion reports (same data, read before this one was written):** [Copart-capital-allocation-20261218.md](Copart-capital-allocation-20261218.md) (`DISCIPLINED ALLOCATOR` / `SPREADSHEET REQUIRED`) · [Copart-incentives-20261218.md](Copart-incentives-20261218.md) (`MIXED / MONITOR INCENTIVE DRIFT`) · [Copart-research-20261216.md](Copart-research-20261216.md) (superseded by this report; see Section 0).
**Disclaimer:** For research and learning only. Not personalized investment advice.

---

## 0. Why this report replaces the December 16 research report

The December 16 report and the December 18 capital-allocation report reached **opposite valuation verdicts from the same data** (the incentive audit flagged this as an investor-bias risk). This refresh finds three causes and corrects them:

| # | Issue in the Dec 16 report | Correction here | Effect |
|---|---|---|---|
| 1 | "Spot-share P/E 19.2x" divided FY2026 net income ($1,484.3M) by the post-buyback share count (872.26M). FY2026 net income contains **$146.8M of pre-tax interest income** (~$118.4M after tax) on cash that has now been spent on buybacks and ACV. | Earnings power is normalized: legacy EBIT × (1 − tax) + interest on the remaining excess cash + ACV run-rate = **$1,289.2M**, or **$1.478 per current share** (Estimate). | P/E on normalized earnings is **22.0x**, not 19.2x. |
| 2 | Base case grew EPS 10%/yr from $1.49 *and* gave credit for the completed share shrink. That counts the buyback twice. | Base case starts from $1.478 (already on the 872.26M share count) and adds only *future* buybacks. | Base 3-year target falls from $47.60 to **$38.40**. |
| 3 | The 2026 buybacks were rated "textbook Buffett-style ★★★★★". The capital-allocation audit shows $1.63B of FY2026 buybacks at 24.3x P/E is under water by $219.8M, and the basic share count rose 5.14% over FY2017–FY2026. | Buybacks rated on the full record (Section 5). | Management score lowered from ★★★★ to ★★★. |

Result: this report agrees with the capital-allocation report — **a high-quality business at a price that gives no clear margin of safety.**

---

## Pre-step: AI Research Bias Self-Awareness

### Information richness rating: **Grade A (information-rich)**

| Item | Assessment |
|---|---|
| Profile | Listed since 1994; S&P 500; 30+ years of audited SEC filings; wide sell-side and quality-fund coverage; industry data from CCC Intelligent Solutions. |
| AI research trap | **Consensus and "compounder halo" anchoring.** Twenty years of "wide-moat compounder" text dominate the corpus. The 2025–2026 facts (a top insurer moved volume to IAA, flat FY2026 revenue, CEO change, a $1.85B acquisition) are thin in that corpus. |
| Counter-strategy | Ask why smart holders sold the stock down **−48.99%** from the $63.85 high (incentive report). Normalize earnings for lost interest income. Test the price against owner earnings, not against the old multiple. |

### AI research limitations statement
- Sources are public: SEC filings, earnings-call transcripts (third-party, not checked against audio), Macrotrends, StockAnalysis, CCC, press releases. No insurer RFP data, yard-level audits, or dealer channel checks.
- The identity of the lost insurer (widely reported as Progressive) comes from secondary sources. **Copart never names the customer.**
- Cash after December 8, 2026 is an **Estimate** (October 31 cash minus disclosed buybacks).
- Peer quotes (RB Global, OPENLANE) are from early-December snapshots, not same-day closes.

### Bias self-check
- [x] **Certainty from business or from data volume?** The high-confidence parts (fee-based model, net cash, owned land) come from filings. The low-confidence parts (insurer share shifts, ACV margins, autonomy) stay low even with more commentary.
- [x] **Half the data test:** With only the 10-K, 10-Q and price, the conclusion stays the same: normalized P/E ~22x, owner-earnings yield 4.37% < 4.97% 10-year Treasury.
- [x] **Consensus overlap:** Sell-side consensus is mostly "buy the dip". This report does not follow it, because the dip happened together with a fall in per-share earnings power (lost interest income, ACV drag, legacy EBIT −11.17% in Q1 FY2027).
- [x] **Under-rated hidden quality?** Possible. If the Q1 FY2027 cost spike reverses as management says, the base case is too low (see bull case).

---

## Module 1: Data Collection & Cross-Validation

> Data rule: every key figure has ≥2 independent sources and was checked with `tools/financial_rigor.py` (exact Decimal). Logs are in the Appendix.

### 1.1 Market snapshot (December 17, 2026 close)

| Metric | Value | Source / Verification |
|---|---|---|
| Share price | **$32.57** | StockAnalysis / Fidelity / StatMuse (0.00% gap) |
| Basic shares outstanding | **872,262,440** (Dec 8, 2026) | Q1 FY2027 10-Q cover page |
| Market cap | **$28,409.59M** | `verify-market-cap`: $32.57 × 872.26M → 0.00% gap ✅ |
| 52-week range / all-time high | $25.72 – $41.79 (intraday) · closing low $26.27 (Oct 14, 2026) · all-time high $63.85 (2025) | StockAnalysis and Dec 16 report (range); incentive report (closing low = CEO option strike); Macrotrends ($63.84) |
| Cash + AFS securities (Oct 31, 2026) | **$2,252.0M** | 10-Q $2,252.01M vs. StockAnalysis $2,250M (0.04%) ✅ |
| Buybacks Nov 1–Dec 8, 2026 | 36.78M shares, **$1,165.8M** | 10-Q subsequent-events note; release of Dec 1 showed 28M / $895M to that date (consistent) |
| Gross cash, Dec 8 (pro forma) | **~$1,086M** (Estimate) | $2,252.0M − $1,165.8M |
| Excess cash after customer float | **~$345M** (Estimate) | Capital-allocation report §2.3 (float $386.8M legacy + $354.1M ACV payables) |
| Bank debt / lease liabilities | **$0** drawn ($1.25B revolver undrawn) / **$134.9M** | 10-Q Note 5; leases $20.85M current + $114.03M non-current |
| Enterprise value | **~$27,458M** (Estimate) | $28,409.6M − $1,086.2M + $134.9M |
| Dividend | none | — |

### 1.2 Five-year financials (USD M, except per share)

| Metric | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | 4-yr CAGR |
|---|---:|---:|---:|---:|---:|---:|
| Revenue | 3,501 | 3,870 | 4,237 | 4,647 | **4,666.2** ✅ | 7.45% |
| YoY growth | +29.9% | +10.5% | +9.5% | +9.7% | **+0.41%** | — |
| Gross margin | 45.9% | 44.9% | 45.0% | 45.2% | 44.7% | — |
| Operating income | 1,375 | 1,487 | 1,572 | 1,697 | **1,652.6** ✅ | 4.71% |
| Operating margin | 39.3% | 38.4% | 37.1% | 36.5% | **35.4%** | −390 bps |
| Net income | 1,090 | 1,238 | 1,363 | 1,552 | **1,484.3** ✅ | 8.02% |
| Diluted EPS ($) | 1.13 | 1.28 | 1.40 | 1.59 | **1.55** | — |
| Operating cash flow | 1,176.7 | 1,364.2 | 1,472.6 | 1,799.8 | 1,604.5 | — |
| CapEx | 337.5 | 516.6 | 511.0 | 569.0 | 337.4 | — |
| **FCF (OCF − CapEx)** | 839.2 | 847.6 | 961.6 | 1,230.8 | **1,267.1** | — |
| FCF / net income | 77.0% | 68.5% | 70.5% | 79.3% | 85.4% | — |

*Sources: SEC 10-K (EDGAR XBRL), Macrotrends, StockAnalysis. FCF is computed from the 10-K cash-flow statement (capital-allocation report §4.1). Macrotrends shows FY2026 FCF $1,275M (0.6% gap; different CapEx line). Revenue and net income cross-validated in the Appendix.*

### 1.3 Latest quarter: Q1 FY2027 (quarter ended Oct 31, 2026; reported Dec 1, 2026)

| Metric | Q1 FY2027 | YoY | Source |
|---|---:|---:|---|
| Revenue | $1,210.9M (incl. ~$32M ACV for 16 days) | +4.8% (legacy ~+2.1%) | 10-Q; Grafa / Finviz release |
| Gross profit / margin | $502.0M / **41.46%** | −6.5% / vs. 46.5% | 10-Q; computed 502.0 ÷ 1,210.9 |
| Net income | **$327.0M** | **−19.0%** | Release; Grafa (cross-validated) |
| Legacy EBIT (ex-ACV, ex-$17.3M deal cost) | — | **−11.17%** | Capital-allocation report §1.3 |
| Global / US / international units | — | −1.6% / −4.4% / +11.4% | Q1 call (Adair), Singju Post / Yahoo transcript summaries |
| Operating expense per unit | — | **+12.9%** | Q1 call |
| US insurance assignments excl. the lost customer | — | +3.6% (Q4 FY2026: +2.3%) | Incentive report (call transcripts) |

### 1.4 2026 capital deployment (four months after the CEO change)

| Use | Amount | Price / terms |
|---|---:|---|
| ACV Auctions (closed Oct 16, 2026) | **$1,849.7M** consideration + $175.1M ACV debt repaid | $10.50/share cash; 45% premium to unaffected price; goodwill ~$1,119M (10-Q Note 2) |
| Buybacks Q1 FY2027 (Aug–Oct) | $719.6M | 25.39M shares at $28.34 |
| Buybacks Nov 1–Dec 8 | $1,165.8M | 36.78M shares at $31.70 |
| **Total** | **~$3.86B** | Basic shares 926.30M → 872.26M (**−5.83%**) |

---

## Module 2: Business Essence — Duan Yongping ("the right business")

### 2.1 One sentence
**Copart is a fee-based auction toll road between a few large car insurers who must dispose of total-loss cars and about a million buyers worldwide, backed by owned yard land that rivals cannot easily copy.**

### 2.2 Revenue structure (FY2026, USD M)

| Line | Amount | Share | Model |
|---|---:|---:|---|
| US service revenue | 3,388.3 | 72.6% | Agent: fees from seller and buyer, towing, storage, title. No inventory risk. |
| International service revenue | 581.2 | 12.5% | Same agent model (UK, Germany, Brazil, Spain, Canada and others) |
| US vehicle sales | 419.1 | 9.0% | Principal: buys and resells cars; low margin |
| International vehicle sales | 277.5 | 5.9% | Principal (mainly UK/Germany) |
| **Total** | **4,666.2** | 100% | Service = 85.1% |
| ACV Auctions (from Oct 16, 2026) | ~$850M 2026 guidance (pre-deal) | ~15.3% of pro-forma revenue ($850M of ~$5,540M) | Digital dealer-to-dealer wholesale; asset-light; GAAP loss-making |

*Source: FY2026 10-K segment data; ACV 2025 results release (Business Wire, Feb 23, 2026).*

```mermaid
xychart-beta
    title "Copart revenue ($M) FY2022–FY2026"
    x-axis [FY2022, FY2023, FY2024, FY2025, FY2026]
    y-axis "Revenue ($M)" 0 --> 5200
    bar [3501, 3870, 4237, 4647, 4666]
```

Operating margin: 39.3% → 38.4% → 37.1% → 36.5% → 35.4% (FY2022–FY2026) → ~30% GAAP in Q1 FY2027.

### 2.3 Business model canvas

| Question | Answer (fact / judgment) |
|---|---|
| One-time or recurring? | Recurring. Insurers produce total-loss cars every day; Copart is paid per car. (Fact) |
| Hardware / software / platform? | A physical-digital platform: yards plus an online auction (VB3, fully online since 2003). (Fact) |
| Who pays? | Both sides. Buyer fees scale with sale price; seller fees are negotiated with insurers. (Fact) |
| Customer lock-in | Moderate. IT integration, title processing and storm capacity create friction, but a top insurer moved most of its volume to IAA in 2025–2026. (Fact + judgment) |
| Demand driver | US total-loss frequency: **23.1%** of claims in 2025 (record) and **23.5%** through Q2 2026 (CCC Crash Course 2026; CCC mid-year update via Insurance Journal / Repairer Driven News). Older cars and costly sensors push more cars past the write-off line. |

### 2.4 Margin vs. peers (why higher)

| Company | Main business | Operating margin | Balance sheet |
|---|---|---:|---|
| Copart | Salvage auctions (+ ACV from Oct 2026) | 35.4% (FY2026) | Net cash, $0 bank debt |
| RB Global (RBA) | Heavy equipment (Ritchie Bros.) + salvage (IAA) | ~16–17% TTM (StockAnalysis 16.69% to Mar 2026; CompaniesMarketCap 15.93% Aug 2026) | Net debt after IAA purchase |
| OPENLANE (OPLN) | Digital dealer wholesale | ~11–15% TTM (StockAnalysis 10.92% to Mar 2026; Motley Fool 14.50%) | GAAP net loss TTM (EPS −$0.75, Motley Fool) |

Three causes (judgment, supported by filings): (1) **owned land** — land is $2,501.2M of $5,220.3M gross PP&E, so rent inflation does not hit Copart; (2) **global buyer pool** — higher bids lift buyer fees and lower insurers' net claim cost; (3) **storm capacity** — spare land absorbs catastrophe surges that smaller players cannot.

### 2.5 Operating leverage works both ways
In Q1 FY2027, units fell 1.6% while operating cost per unit rose 12.9%. Gross margin fell 500 bps. Yard costs (land, property tax, labor) are mostly fixed, so small volume losses cut margins fast. Management says cost per unit will improve over the next 2–3 quarters (Q1 call). **This is a forecast, not yet a fact.**

> **Duan Yongping's question:** *What makes this business good, in one sentence?*
> **Answer:** Insurers cannot avoid total-loss claims, buyers must go where the cars are, and yard land near cities is hard to get. Even in its weakest year in a decade (FY2026), Copart earned a 31.8% net margin and $1.27B of FCF. **But on the other side:** the 2025–2026 data show the business is a contested duopoly with powerful customers, not a monopoly.

---

## Module 3: Economic Moat — Warren Buffett

### 3.1 Five moat types

| Moat type | Rating | Evidence | Counter-evidence |
|---|:---:|---|---|
| Scale / owned land | ★★★★★ | Land $2.50B gross; storm surge capacity; zoning makes new yards slow (judgment). Net PP&E/revenue median 0.74 (capital-allocation report). | IAA (RB Global) runs a national network too; land is necessary, not sufficient. |
| Two-sided network effect | ★★★★ | ~1M registered buyers in 185+ countries (company data, Dec 16 report). More cars → more bidders → higher prices → more cars. | US market supports two networks; IAA kept enough liquidity to win a top carrier. |
| Switching costs | ★★★ | Title processing, IT integration, catastrophe response. | A top insurer moved from ~75/25 to ~90/10 in IAA's favor from January 2026 (secondary sources; customer not named by Copart). |
| Brand / pricing power | ★★★ | Buyer fees have risen without visible buyer loss. | Seller-side price power is limited: insurers buy on total cost and cycle time; IAA cut salvage take rate ~30 bps by choice (incentive report). |
| Technology / patents | ★★ | First fully online salvage auction (2003). | Online bidding is now standard; technology supports the moat, it is not the moat. |

**Overall: ★★★★ (wide moat, narrowed at the seller edge since 2025).**

### 3.2 Competition by segment

| Segment | Copart position | Main rivals | Late-2026 state |
|---|---|---|---|
| US salvage | No. 1 (~50% share, Estimate) | RB Global/IAA (~30–35%, Estimate) | IAA improved cycle times and won share with price. US insurance units −8% in FY2026 (incentive report). |
| International salvage | Leader in UK, Brazil; growing in Germany, Spain | Synetiq (IAA UK), local dismantlers | International units +11.4% (Q1 FY2027); service revenue $581M. |
| US dealer wholesale | ACV: 829,276 units in 2025, $10.4B GMV (ACV release) | Manheim (Cox), OPENLANE, Carvana/ADESA | Fragmented; lower margins; no land moat. |
| Heavy equipment | Purple Wave (80%, bought FY2024 with stock) | RB Global (Ritchie Bros.) | Small; cyclical. |

### 3.3 Moat trend
- **FY2021–FY2024:** widened (IAA struggled after its spin-off).
- **FY2025–FY2026:** narrowed at the seller edge (one top carrier lost; US insurance units −8% in a record total-loss year).
- **Next 5 years (judgment):** core salvage moat stable; consolidated moat diluted by ACV (lower-moat business), unless Copart links ACV dealers, Copart yards and Copart's global buyers into one liquidity pool.

> **Buffett's question:** *Will this moat still exist in 10 years? What could destroy it?*
> **Answer:** The land and buyer network will very likely still exist in 2036. Two forces could erode the *economics*: (1) a long price war with IAA that moves value to the top insurers; (2) autonomy cutting crash frequency faster than repair complexity raises total-loss frequency. The first force is already visible in the data.

---

## Module 4: Inversion & Risk List — Charlie Munger

### 4.1 Paths to failure

| Path | Probability (5–10 yr, judgment) | Impact | Early signal |
|---|:---:|:---:|---|
| 1. Seller-fee price war with IAA | Medium (30%) | High (−300 to −600 bps EBIT margin) | Second top-10 carrier moves; US service revenue down 3+ quarters in a row |
| 2. ACV fails to earn its cost | Medium (30%) | Medium ($1.85B at risk; ~$1.12B goodwill) | ACV still GAAP loss-making in FY2028; goodwill impairment; ACV CEO leaves |
| 3. Cost creep becomes permanent | Medium (25%) | Medium | OpEx/unit still up YoY by mid-2027 |
| 4. Incentive drift (CEO option is price-only and gains from buybacks) | Medium (25%) | Medium | Buybacks above ~25x owner earnings; revolver-funded buybacks; option repricing |
| 5. Autonomy reduces crashes | Low over 10 yr; higher over 20 yr | Severe | Total-loss frequency peaks and falls while miles driven are stable |
| 6. EV battery storage rules on yards | Low-medium | Medium (CapEx) | New state/federal fire-spacing rules — **not modeled** (see Section 7.7) |
| 7. Succession | Medium | Medium | Adair (back as CEO since Jul 31, 2026) is the Chairman's son-in-law; the non-family CEO lasted ~2 years as sole CEO |

### 4.2 Historical analogies and mental models
- **Duopoly economics (Moody's/S&P, Visa/Mastercard):** duopolies earn high returns while both sides compete on service. A newly levered entrant buying share (RB Global after IAA) can cause a price war. **But on the other side:** levered challengers usually hit a margin floor; RB Global trades at ~37x TTM P/E (Motley Fool, Dec 4), so its owners expect margin gains, not endless discounting.
- **Marketplace diworsification (KAR Global before the IAA spin-off; eBay + Skype):** a strong core buying a weaker adjacent marketplace with surplus cash. ACV is ~6.5x all of Copart's prior M&A in 10 years combined.
- **ADAS repair-complexity paradox:** sensors raise repair cost and push more cars to total loss. Near-term tailwind; only true high-level autonomy is a headwind.
- **Customer concentration game theory:** big insurers keep the No. 2 vendor alive on purpose. A dominant supplier cannot take all the surplus when a credible No. 2 exists.

### 4.3 Bear case (why smart investors do not buy)
1. **Earnings power fell more than the headline P/E shows.** Lost interest income (~$118M after tax), ACV drag and legacy EBIT −11.17% mean normalized EPS (~$1.48) is *below* FY2026 EPS ($1.55) even after a 5.83% share shrink.
2. **Owner-earnings yield 4.37% is below the 4.97% 10-year Treasury** (capital-allocation report). The price needs ~5.3–5.6%/yr perpetual growth to clear a 10% hurdle.
3. **Revenue +0.4% in FY2026; units still falling** (−1.6% in Q1 FY2027).
4. **Big deal after a CEO change:** $1.85B for a business that lost $66M (GAAP) in 2025 and guided a $50–54M GAAP loss for 2026.

### 4.4 Bias self-audit
- **Anchoring:** $32.57 "feels" cheap vs. $63.85. The $63.85 price was ~40x earnings (Macrotrends showed 40.15x on Apr 30, 2025). Ignore it.
- **Halo/liking:** the founder family is back and buying stock with company cash. That is not the same as buying at a discount to value.
- **Authority:** quality funds own CPRT; the incentive report notes Akre trimmed 7.12% in Q3 2026.
- **Survivorship:** Copart's 30-year record is a survivor's record; most salvage operators did not compound like this.

> **Munger's question:** *Where am I most likely wrong? Why would a smart person not buy?*
> **Most likely error in this report:** treating Q1 FY2027 cost spikes as structural. If costs normalize and US insurance units ex-lost customer keep growing ~3%, the bull case is closer than the base case. **Why a smart person does not buy:** at $32.57 the owner earns less than a Treasury bond yield today and needs growth to return in a duopoly whose customers just showed they can move volume.

---

## Module 5: Management — Duan Yongping ("the right people") + Buffett ("integrity")

### 5.1 Leadership
- **Willis J. Johnson** — founder (1982), Chairman, ~5.4–5.7% owner (proxy base differs).
- **A. Jayson (Jay) Adair** — Johnson's son-in-law; joined 1989; CEO 2010–2022, co-CEO, then Executive Chairman; **back as CEO from July 31, 2026**. $1 salary; paid only in stock options.
- **Jeffrey Liaw** — CFO 2016, co-CEO 2022, sole CEO 2024; stepped down July 31, 2026. His option price hurdles were removed at exit (incentive report).
- **Family stake:** 9.03% of shares (~$2.57B at $32.57). Single share class, one vote per share.

### 5.2 Key decisions

| Period | Decision | Result | Rating |
|---|---|---|:---:|
| 1990s– | Own yard land instead of leasing | Structural cost edge vs. IAA; storm capacity | ★★★★★ |
| 2003 | Move all auctions online (VB2/VB3) | Global buyer pool a decade ahead of IAA | ★★★★★ |
| 2007– | International expansion | $859M international revenue (FY2026); units +11.4% in Q1 FY2027 | ★★★★ |
| FY2020–FY2025 | Hold cash; no buybacks at 29x–36x P/E | Avoided overpaying; but cash reached 52% of equity earning ~3.9% vs. ~29% operating ROIC | ★★★ |
| 2024–2026 | Hold seller pricing vs. IAA | Lost most of one top carrier's volume; FY2026 revenue +0.4% | ★★ |
| FY2026 (Feb–Apr) | $1.63B buyback at $37.63 (24.3x P/E) | Under water by $219.8M at $32.57 | ★★ |
| Aug–Dec 2026 | $1.89B buyback at $28.34–$31.70 (19x–21x) | Retired 5.83% of shares near the low | ★★★★ |
| Oct 2026 | ACV for $1.85B cash (~2.4x 2026 revenue guide, EV basis) | Too early; EPS-neutral first full year per management | ★★★ (pending) |
| Dec 2026 | 20M-share CEO option (2.29% of shares), price-only, tranche 1 strike at $26.27 low | Passed with 55.80% of votes cast (~50.3% ex-family, Estimate); say-on-pay support 95.7% → 81.0% in two years | ★★ |

### 5.3 Capital-allocation record (capital-allocation report, tool outputs)
- 10Y ROIIC **28.92%**; 5Y 20.36%; 3Y **13.83%**; FY2026 negative → decaying.
- Per-share $1 test: **2.63** of value per $1 retained (multiple-neutral).
- Basic share count **+5.14%** FY2017–FY2026 despite $2.0B of buybacks (option exercises); −0.99% when extended to Dec 8, 2026.
- Buyback timing counter-cyclical: spend-weighted P/E 21.95x vs. 26.22x simple average.

### 5.4 Shareholder alignment (incentive report)
- **For:** $1 salary; options only; 5-year cliff; shares held to year 10; no severance; one share = one vote; GAAP operating income as bonus metric for other executives.
- **Against:** CEO option has no operating/ROIC test and rises with buybacks the CEO controls; **zero open-market buys** by the Chairman, CEO, former CEO or CFO in 3+ years through a −49% drawdown; pledging waiver for the Chairman (up to 20% of his shares); Adair sold 1.1M shares ($66.52M) at $57.77–$63.79 in 2024; average director tenure ~17 years.

**Management rating: ★★★ (owner-operator with real skill; 2026 incentive design and the FY2026 buyback lower the score).**

> **Duan Yongping's question:** *If the CEO retires, can the company stay competitive?*
> **Answer:** The assets (land, buyer network, title operations) stay. Commercial judgment did not: in 2024–2026, under a non-family CEO, the company lost share and the board brought Adair back. That shows key-person dependence. A strong bench below Adair is not yet visible.

---

## Module 6: Industry & Civilization Trend — Li Lu

### 6.1 Paradigm shift?
Not a "civilization-level" shift for Copart's core. The relevant long trends:
1. **2026–2036 — complexity inflation (tailwind):** cars carry costly sensors, aluminum and battery packs; repair costs rise faster than car values; total-loss frequency at records (23.1% in 2025, 23.5% H1 2026, CCC). The US car park keeps aging. Emerging-market demand for repairable US cars supports Copart's export buyer base.
2. **2036–2050 — autonomy (wildcard):** if high-level autonomous driving takes a large share of miles, crash frequency falls. ACV (dealer wholesale) and Purple Wave (equipment) shift Copart toward remarketing of all used assets, which survives a low-crash world. **But on the other side:** that hedge moves Copart into businesses with weaker moats.

### 6.2 TAM and position in the value chain

| Layer | Addressable revenue (Estimate, low confidence) | Copart pro-forma revenue | Notes |
|---|---:|---:|---|
| Global salvage remarketing | ~$12–15B | ~$4.7B | US mature; Europe/LatAm under-penetrated |
| US dealer wholesale (D2D) | ~$10–12B | ~$0.85B (ACV 2026 guide) | Manheim dominant |
| Heavy equipment | ~$4–6B | small (Purple Wave) | RB Global dominant |
| **Total** | **~$26–33B** | **~$5.5B** | TAM figures carried from the Dec 16 report; no primary source — treat as order-of-magnitude only |

Value-chain position: Copart sits between **concentrated suppliers** (top US auto insurers) and **fragmented buyers** (~1M). Supplier concentration is the main structural weakness; the 2026 carrier loss proved it.

> **Li Lu's question:** *Looking back from 2046: Standard Oil or 3Com?*
> **Answer:** Closer to an infrastructure rail (a pipeline-like network) than to 3Com. Cars will still age, flood and come off lease, and need storage, title work and cross-border sale. But a rail with two lines and powerful shippers earns infrastructure returns, not monopoly returns. Growth will likely look like a mature industrial compounder, not like the last 20 years.

---

## Module 7: Valuation & Margin of Safety — Buffett + Duan Yongping

> All ratios and scenarios computed with `tools/financial_rigor.py` / `tools/terminal_value.py`, or with the exact-Decimal script logged in the Appendix. Scenario parameters are **analytical assumptions, not facts.**

### 7.1 Current pricing

| Metric | Value | Basis |
|---|---:|---|
| P/E (TTM GAAP diluted EPS $1.49) | **21.86x** | `verify-valuation` (earnings yield 4.57%) |
| P/E (FY2026 EPS $1.55) | 21.01x | Decimal script |
| **P/E (normalized, $1.478 on 872.26M shares)** | **22.04x** | Normalized NI $1,289.2M (Estimate; §0) |
| Price / owner earnings | **22.88x** (OE yield 4.37%) | Capital-allocation report, pro-forma OE $1,241.4M |
| P/B | 3.36x (ROE 15.36%) | BVPS $9.701 |
| P/FCF (FCF/share $1.368) | 23.81x (FCF yield 4.20%) | `verify-valuation` |
| P/S (TTM revenue $4,722.1M) | 6.02x | Decimal script |
| EV / TTM revenue | 5.81x | EV ~$27,458M (Estimate) |
| EV / pro-forma revenue (with full-year ACV) | 4.96x | +$818M ACV (Estimate) |

**Why normalized EPS ≈ TTM EPS:** the 5.83% share shrink adds ~6% per share; lost interest income (~$118M after tax, ~8% of FY2026 NI) and the ACV drag take it back. The buyback did not raise per-share earnings power; it replaced interest income with a smaller share count.

### 7.2 Reverse DCF
On pro-forma owner earnings of $1,241.4M and r = 10%, the price implies **5.34% perpetual growth** (Gordon solve; capital-allocation report). Copart's 10-year revenue CAGR was 13.91% and FY2022–FY2026 net-income CAGR 8.02%. **So:** 5.3% is reachable if the moat holds, but it is not a low bar after a year of +0.4% revenue.

### 7.3 Historical and peer multiples

| Reference | P/E | Source |
|---|---:|---|
| CPRT 10-year average | ~29.7–29.9x | Wisesheets (29.73x); Dec 16 report (Macrotrends, 29.91x) |
| CPRT trough (visible history) | **16.19x** (Oct 31, 2016) | Macrotrends monthly series |
| CPRT October 2026 low | ~16.9x ($26.27 / FY2026 EPS $1.55) | Decimal check; YCharts showed 17.61x on Oct 9, 2026 |
| CPRT now | 21.9x TTM / 22.0x normalized | This report |
| RB Global (RBA) | ~36.9x TTM / ~17x forward (Sep 22) | Motley Fool (Dec 4: $95.87, mcap $17.38B); Yahoo (forward). Single-date snapshots; not cross-validated |
| OPENLANE (OPLN) | GAAP loss; ~25.3x normalized; ~21.5x forward | Motley Fool (Dec 1: $34.46, mcap $4.24B); Morningstar; Yahoo |

Judgment: CPRT trades ~26% below its own 10-year average and near peers' forward multiples, with about two to three times their operating margin (35.4% vs. ~11–17%). **But on the other side:** the old average was set when revenue grew 10%+ a year; it is not a fair anchor for a business that grew 0.4% last year.

### 7.4 Three scenarios (3-year horizon, FY2029E) — "expensive or cheap?"

Start EPS: **$1.478** (normalized, on 872.26M shares). Tool: `three-scenario --eps 1.478 --growth 0.13 0.0569 -0.0596 --pe 27 22 16`.

| Scenario | Prob. | EPS CAGR | Exit P/E | FY2029E EPS | Target | vs. $32.57 |
|---|:---:|---:|---:|---:|---:|---:|
| Bull | 20% | +13.0% | 27x | $2.13 | **$57.60** | +76.8% |
| Base | 55% | +5.7% | 22x | $1.74 | **$38.40** | +17.9% (5.6%/yr) |
| Bear | 25% | −6.0% | 16x | $1.23 | **$19.70** | −39.6% |
| **Probability-weighted** | 100% | — | — | — | **$37.56** | **+15.3% (4.9%/yr)** |

**Derivation (absolute fundamentals first, then growth):**

| Item | Bull | Base | Bear |
|---|---:|---:|---:|
| Legacy revenue growth / FY2029E legacy revenue | 7%/yr → $5,716M | 4%/yr → $5,249M | 0% → $4,666M |
| Legacy EBIT margin (TTM legacy ~34.0%) | 35.5% → $2,029M | 33.5% → $1,758M | 30.0% → $1,400M |
| ACV revenue / EBIT (after amortization) | 15%/yr → $1,293M / +$103M (8%) | 10%/yr → $1,131M / +$30M | 5%/yr → $984M / −$60M |
| Net income (20% tax; no interest income) | **$1,706M** | **$1,431M** | **$1,072M** (−27.8% vs. FY2026) |
| Shares (future buybacks less option/SBC dilution) | 800M | 820M | 872M (buybacks only offset dilution) |
| EPS | $2.133 | $1.745 | $1.229 |

- **Bear anchor (absolute):** FY2029E net income ~**$1.07B** = flat legacy revenue (another carrier loss offsets growth) + margin reset to 30% (fee concessions + cost creep) + ACV loss continuing (2026 standalone guide: −$50M to −$54M GAAP before Copart's purchase amortization). **Bear exit P/E 16x** is anchored to Copart's visible trough of **16.19x** (Oct 2016, Macrotrends) and the ~16.9x reached at the October 2026 low — not to the current multiple.
- **Base exit P/E 22x** = today's multiple (no re-rating), 26% below the 10-year average.
- **Bull exit P/E 27x** stays below the 10-year average (~29.8x).
- **Bull TAM check:** FY2029E bull revenue $7.01B. Against the low TAM estimate ($26B), a 50% share cap gives a $13.0B ceiling; 80% of it is $10.4B. $7.01B < $10.4B → passes. **Caveat:** the TAM figure is unsourced. If the true served TAM were below ~$17.5B, the bull case would breach the 80% line. Bull legacy growth (7%/yr) is half the 10-year revenue CAGR (13.91%); ACV bull growth (15%/yr) is between its 2025 growth (+19%) and 2026 guide (+11–13%).

**3-year verdict:** the base case returns ~5.6%/yr and the weighted case ~4.9%/yr — **below a 10% hurdle. The stock is roughly fairly priced, not cheap.** The downside (bear −39.6%) is larger than the base upside (+17.9%).

### 7.5 Ten-year discounted valuation (position-size stress test)

> Role: the 3-year model judges "expensive or cheap". The 10-year model only stress-tests position size. A fail here cannot by itself change the decision to "avoid".

**Inputs and reasons**
- **r = 10.0%, USD** (USD range 9%–11.5%). Risk-free: US 10-year Treasury 4.97% on Dec 17, 2026 (Investing.com 4.971%, TradingEconomics 4.98%). The audit tool printed its built-in USD benchmark (4.70%); r = 10% is inside the range on either basis. β = 1.0.
- **ROIC = 18%** (steady-state incremental). Between the recent 3-year ROIIC (13.83%) and stock ROIC (26.68% FY2026, capital-allocation report). Pulled below the stock figure because ACV ($1.85B, ~$1.9B of goodwill + intangibles) earns far less than the legacy yards.
- **g (after year 10) = 2.0% / 3.0% / 4.0%** (USD cap 4%). g does not move with r.
- **r − g = 8.0 / 7.0 / 6.0 pp** — all ≥ 5 pp → valid (not "scenario reference only").
- **Terminal P/E** = (1 − g/ROIC)/(r − g) = **11.1x / 11.9x / 13.0x**.
- **10-year net income** from normalized $1,289.2M: 2% / 6% / 9% CAGR → $1,571M / $2,309M / $3,052M.
- **k (buyback yield − dilution) = 2.5%/yr** (OE yield 4.37% less growth reinvestment and ~0.5%/yr dilution from the CEO option and SBC).

**Audit (`terminal_value.py audit`) → 【准出】 exit code 0.** C1 ✓, C2 ✓, C3 ✓ with one warning (EV battery yard rules = unmodeled; see 7.7).

| Tier | Prob. | 10-yr NI CAGR | FY2036E NI | g | Exit P/E | 10-yr IRR (incl. k) |
|---|:---:|---:|---:|---:|---:|---:|
| Bear | 25% | 2% | $1,571M | 2% | 11.1x | **−2.25%** |
| Base | 55% | 6% | $2,309M | 3% | 11.9x | **+2.17%** |
| Bull | 20% | 9% | $3,052M | 4% | 13.0x | **+5.87%** |
| **Expected** | | | | | | **+1.81%** (vs. r 10% → −8.19 pp) |

**Discount-rate sensitivity (`flip`)**

| r | Expected IRR | vs. r | Result | In USD range? |
|---:|---:|---:|---|---|
| 8.0% | +5.23% | −2.77 pp | Fail | No (reference only) |
| 9.0% | +3.36% | −5.64 pp | Fail | Yes |
| **10.0%** | **+1.81%** | **−8.19 pp** | **Fail** | Yes |
| 11.0% | +0.48% | −10.52 pp | Fail | Yes |
| 12.0% | −0.67% | −12.67 pp | Fail | No (reference only) |

**Flip verdict: 【STABLE】 — does not flip at ±2 pp or ±1 pp.** Not "sensitive to discount rate".

**Reading the result:** most of the gap is multiple compression: 21.86x today → 11.9x in year 10 costs **−5.9%/yr**. The formula P/E (~12x) is below Copart's lowest visible market multiple (16.2x), so this test is strict by design. For the base tier to return 10%/yr, the price would need to be ~**$15.3** (Decimal script). The test says: **this is not a stock to hold as a very large position at today's price.**

### 7.6 Valuation divergence reconciliation (required: quality is high, valuation tests are weak)

| Lens | Result | Role |
|---|---|---|
| Modules 2–6 (business, moat, management, risk, trend) | High quality, moat ★★★★, management ★★★ | Decides *whether* to own it |
| 3-year scenarios | Base +5.6%/yr; weighted +4.9%/yr; bear −39.6% | **Pricing judgment** — decides *when* to buy |
| Owner-earnings napkin test | 4.37% OE yield < 4.97% Treasury | Confirms the pricing judgment |
| 10-year stress test | Expected IRR +1.81% vs. 10%; stable fail | **Position-size cap only** |

How the conclusion forms: the "wait" verdict comes from the **3-year pricing judgment and the owner-earnings test**, not from the 10-year test. The 10-year test only caps the position size. The quality score keeps CPRT on the watchlist and supports holding an existing position; it does not justify paying ~22x for normalized earnings that fell this year.

### 7.7 Model limitations
1. **Unmodeled risk (audit C3 warning): EV battery storage / fire rules for salvage yards.** New spacing or containment rules could lift CapEx and cut FCF conversion. Not in any scenario.
2. Normalized earnings depend on estimates of ACV run-rate (16 days of data) and excess cash; ACV's 2026 standalone GAAP loss guide (−$50M to −$54M) is ~3x the run-rate used. If that larger loss persists (before any extra purchase amortization), normalized EPS is ~$1.45, not $1.48.
3. The terminal formula P/E assumes growth falls to 2–4% after year 10. If Copart still grows 6–8% in 2036, the exit multiple would be higher and IRR ~3–5 pp higher.
4. TAM figures are unsourced estimates.
5. Peer multiples are early-December snapshots.

### 7.8 Price zones (USD)

| Zone | Price | Normalized P/E | Logic | Action |
|---|---:|---:|---|---|
| Strong buy | **< $24** | < 16.2x | Near the 16.2x historical trough; bear case loss limited | Build a full position (within the cap in 8.2) |
| Buy | **$24 – $28** | 16.2x – 18.9x | ≥10%/yr to the weighted 3-year value ($28.22 = $37.56 ÷ 1.331) | Accumulate in tranches |
| Hold / fair | **$28 – $40** | 18.9x – 27.1x | Below 10%/yr expected; above the bear value | Hold; do not add *(now: $32.57)* |
| Trim | **> $45** | > 30.4x | Needs the bull case; above 10-year average multiple | Reduce |

> **Buffett's question:** *If r is wrong by 2 points, does the conclusion flip? Am I buying the company or the discount rate?*
> **Answer:** It does not flip (fail at every r from 8% to 12%). The "wait" conclusion also does not depend on r: it comes from a 4.37% owner-earnings yield and a ~5% expected 3-year return.

---

## Module 8: Decision Memo

### 8.1 Six dimensions

| Dimension | Conclusion | Confidence |
|---|---|:---:|
| Business quality (Duan) | ★★★★ — Fee-based, recurring, 35% operating margin, 85% FCF conversion in FY2026. Docked one star: FY2026 revenue +0.4%; Q1 FY2027 gross margin −500 bps; ACV adds a lower-margin business. | High |
| Moat (Buffett) | ★★★★ — Owned land + global buyer network. Narrowed at the seller edge: a top carrier moved to IAA in a record total-loss year. | High |
| Management (Duan + Buffett) | ★★★ — Skilled owner-operator (10Y ROIIC 28.92%, counter-cyclical late-2026 buybacks). Against: $1.63B FY2026 buyback at 24x now under water; price-only 20M-share CEO option; no insider open-market buys; key-person dependence. | Medium |
| Biggest risk (Munger) | Seller-fee price war with IAA, plus ACV failing to earn its cost. Both are already visible in the data. | Medium |
| Civilization trend (Li Lu) | ★★★★ for 10 years (complexity raises total losses: 23.1% → 23.5%); uncertain at 20 years (autonomy). | Medium |
| Valuation (Buffett + Duan) | **3-year: fairly priced, no margin of safety** (normalized P/E 22.0x; base $38.40 / +5.6% per year; weighted $37.56; bear $19.70). **10-year stress test: fail, expected IRR +1.81% vs. 10%; flip STABLE (no flip at ±2 pp / ±1 pp) → caps position size.** | Medium-high |

**Valuation override clause:** the 10-year result is not the decision. It only lowers the position cap. The "wait for a better price" call comes from the 3-year pricing judgment (Section 7.6).

### 8.2 Decision

**Overall: HOLD / WATCH — high-quality business, fairly priced. Buy below $28.**

| Investor | Recommendation |
|---|---|
| Not holding | **Wait.** At $32.57 the expected 3-year return is ~5%/yr. Buy in tranches at **$24–$28**; strongly below $24. Position cap **≤ 5%** of portfolio (10-year stress test fail). A token starter (≤ 1–2%) is acceptable only for investors who want to track the company closely. |
| Holding | **Hold. Do not add above $28.** Do not sell on the drawdown alone: the moat and balance sheet are intact. If CPRT is > 5% of the portfolio, reduce toward 5% on strength. |
| Sell signals | (1) A second top-10 US carrier moves volume to IAA; (2) legacy operating income down YoY for 4 quarters in a row (now: 1 quarter); (3) ACV still loss-making at operating level in FY2028, or any ACV goodwill impairment; (4) buybacks funded by the revolver at > 25x owner earnings; (5) price > $45 without earnings acceleration. |
| Add signals | (1) Price < $28; or (2) two quarters of US insurance unit growth > +3% YoY *and* OpEx/unit falling YoY *and* gross margin back above 44%; (3) ACV operating profit positive before FY2028. |

### 8.3 Four masters: commentary based on read source text

> Rule applied: each master's text was read from the repo archive or a known primary source first. No master has commented on Copart; the commentary applies their stated general principles only and does not claim they hold a view on CPRT.

**Warren Buffett**
- Read: *"The key to investing is not assessing how much an industry is going to affect society, or how much it will grow, but rather determining the competitive advantage of any given company and, above all, the durability of that advantage."* — Fortune, "Mr. Buffett on the Stock Market", Nov 22, 1999.
- Read: *"After ten years on the job, a CEO whose company annually retains earnings equal to 10% of net worth will have been responsible for the deployment of more than 60% of all the capital at work in the business."* — 1987 Berkshire letter (as quoted in the companion capital-allocation report).
- Application: Copart's advantage is real, and its *durability* is the question raised by the 2026 carrier loss. Copart retained 100% of earnings for 10 years, so today's equity is almost all management's allocation; the 2026 decisions (ACV, buybacks at 19x–24x) are the test.

**Charlie Munger**
- Read: *"Show me the incentive and I'll show you the outcome."* — Berkshire meetings / *Poor Charlie's Almanack* (as cited in the companion incentive audit).
- Application: the CEO's 20M-share option pays on share price only and gains from buybacks. Watch whether buybacks stay at or below ~22x owner earnings. Insurer incentives (cost and cycle time) explain why one carrier moved to IAA.

**Duan Yongping**
- Read (Xueqiu, 2011-12-31, https://xueqiu.com/1247347556/20637024; repo file `reports/段永平/段永平雪球全量原发言.md`): "商业模式像马，管理层加企业文化像骑师，经营结果就是比赛结果。" (The business model is the horse; management and culture are the jockey.)
- Read (Xueqiu, 2011-09-13, https://xueqiu.com/1247347556/20392583, same file): "如果是因为钱多而做这件事……感觉多半是错的。钱多（相关业务用不掉）就应该回购或派息。" (If a company does something because it has too much cash, it is probably wrong; spare cash should go to buybacks or dividends.)
- Application: Copart's horse is strong. The ACV deal used spare cash for a business outside the core; by Duan's stated standard this needs extra proof. Copart also did what he recommends with spare cash (buybacks). **Note:** this does not show Duan's view on ACV itself.

**Li Lu**
- Read (Peking University Guanghua speech, Oct 23, 2015; repo file `reports/李录/李录演讲与访谈合集.md`): "安全边际就是你付出的价格要远远低于你得到的价值。你对自己的判断越没信心，你需要的安全边际就越大。" (Margin of safety means the price you pay is far below the value you get; the less confident you are, the larger the margin you need.)
- Application: at $32.57 the price is near this report's weighted value ($37.56), not far below it. The ACV and IAA questions lower confidence, so by this principle the required margin is larger, not smaller.

### 8.4 AI analysis confidence vs. investment certainty

| Layer | Level | What it covers |
|---|:---:|---|
| **AI analysis confidence** (data) | **High** | Financials FY2022–Q1 FY2027, share count, buybacks, ACV terms, cash, valuation math: ≥2 sources, ≤1% gaps, tool-verified. |
| **Investment certainty** (business future) | **Medium** | High certainty: the land/buyer-network assets, net-cash balance sheet, and record total-loss frequency. Low certainty: (1) whether IAA's gains stop or become a lasting price war; (2) whether ACV earns its cost; (3) whether Q1 FY2027 cost spikes reverse; (4) autonomy after 2035. These cannot be settled from public filings. |

Conclusions based on full data: margins, cash flow, capital deployment, current valuation multiples. Conclusions based on limited data: insurer share shifts (customer not named by Copart), ACV future margins, TAM size, peer multiples.

---

## Appendix: Cross-Validation & Calculation Log (run 2026-12-18)

### A.1 `tools/financial_rigor.py`

```text
verify-market-cap  price 32.57 × shares 872,262,440 = 28.41B USD | reported 28.41B | 偏差 0.00% ✅
cross-validate FY2026 Revenue (USD M): SEC 10-K 4,666.21 | Macrotrends 4,666.00 (0.00%) | StockAnalysis 4,670.00 (0.08%) ✅ 共识 4,666.21
cross-validate FY2026 Net Income (USD M): SEC 10-K 1,484.27 | Macrotrends 1,484.00 (0.00%) | StockAnalysis 1,480.00 (0.27%) ✅ 共识 1,484.00
cross-validate Q1 FY27 Cash+AFS (USD M): 10-Q 2,252.01 | StockAnalysis 2,250.00 (0.04%) ✅
cross-validate Q1 FY27 Net Income (USD M): 10-Q/Release 327.0 | Grafa 327.0 ✅
cross-validate ACV 2025 Revenue (USD M): Business Wire release 760.0 | Digital Commerce 360 760.0 ✅
cross-validate Dec 17 close (USD): StockAnalysis 32.57 | Fidelity 32.57 | StatMuse 32.57 ✅
verify-valuation  PE 32.57/1.49 = 21.86x (yield 4.57%) | PB 32.57/9.701 = 3.36x (ROE 15.36%) | P/FCF 32.57/1.368 = 23.81x (FCF yield 4.20%) | div 0.00% ✅

three-scenario  price 32.57 | EPS 1.478 | 3 yr
  乐观 (Bull)  13%  27x  2.13  57.6  +76.8%
  中性 (Base)   6%  22x  1.74  38.4  +17.9%
  悲观 (Bear)  -6%  16x  1.23  19.7  -39.6%
  (tool rounds growth display; inputs 0.13 / 0.0569 / -0.0596)
```

### A.2 Exact-Decimal script (normalization and derivations)

```text
legacy NOPAT = 1,604.50 × (1 − 0.19323) = 1,294.46
normalized NI = 1,294.46 + 10.92 (interest on ~$345M excess cash) − 16.21 (ACV run-rate) = 1,289.17 → EPS 1.478 on 872.26M
TTM NI check: 1,484.27 − 403.70 + 327.0 = 1,407.57
Q1 FY27 gross margin = 502.0 / 1,210.944 = 41.46%
after-tax FY2026 interest income = 146.8 × (1 − 0.19323) = 118.43
FCF FY2022–FY2026 = 839.23 / 847.57 / 961.57 / 1,230.76 / 1,267.13
TTM revenue = 4,666.21 − 1,155.03 + 1,210.944 = 4,722.12 ; P/S 6.02x ; EV ~27,458.29 → EV/TTM rev 5.81x ; EV/PF rev 4.96x
P/E normalized 22.04x ; P/E FY2026 21.01x ; P/OE 22.88x
ACV EV / 2026 revenue guide = (1,849.7 + 175.1) / 850 = 2.38x ; equity / 2025 revenue = 2.43x
Bull : legacy 5,716.31 × 35.5% = 2,029.29 ; ACV 1,292.74 × 8% = 103.42 ; NI 1,706.17 ; /800M = 2.133 ; CAGR 13.00%
Base : legacy 5,248.85 × 33.5% = 1,758.37 ; ACV +30.00 ; NI 1,430.69 ; /820M = 1.745 ; CAGR 5.69%
Bear : legacy 4,666.21 × 30.0% = 1,399.86 ; ACV −60.00 ; NI 1,071.89 (−27.78% vs FY2026) ; /872M = 1.229 ; CAGR −5.96%
Weighted target = 0.20×57.6 + 0.55×38.4 + 0.25×19.66 = 37.555 → +15.31% (4.86%/yr) ; base 5.64%/yr
3-yr 10%/yr entry price: base 38.4/1.331 = 28.85 ; weighted 28.22
TAM check: 26,000 × 50% = 13,000 ; × 80% = 10,400 > 7,009.05 bull revenue ✅
10-yr NI: 1,289.17 × 1.02^10 = 1,571.49 ; × 1.06^10 = 2,308.71 ; × 1.09^10 = 3,051.94
Multiple drag base = (11.9048 / 21.86)^(1/10) − 1 = −5.90%/yr ; base-tier 10% IRR market cap = 13,335.4M → $15.29/share
Expected IRR = 0.25×(−2.25) + 0.55×2.17 + 0.20×5.87 = 1.805%
```

### A.3 `tools/terminal_value.py`

```text
audit  USD  r=10.00%  ROIC=18%  g=2.0%/3.0%/4.0%  --rf 0.0497  β=1.0
  C1 ✓ (USD range [9.0%, 11.5%], g cap 4.0%; tool printed built-in Rf 4.70%)
  C2 ✓ Bear r-g=8.0pct PE=11.1x | Base 7.0pct 11.9x | Bull 6.0pct 13.0x
  C3 ✓ IAA price war→情景 | second top carrier loss→情景 | ACV goodwill impairment→情景 |
       autonomous vehicles cut crashes→尾部档 | ⚠ EV battery yard rules→未建模 (written in §7.7)
  【准出】 exit code 0
pe   0.8889/0.0800 = 11.1x | 0.8333/0.0700 = 11.9x | 0.7778/0.0600 = 13.0x
irr  profit 1,571.49 / mcap 28,409.59 / PE 11.1111 / k 2.5% → −2.25%
irr  profit 2,308.71 / mcap 28,409.59 / PE 11.9048 / k 2.5% → +2.17%
irr  profit 3,051.94 / mcap 28,409.59 / PE 12.963  / k 2.5% → +5.87%
flip Δ±2pp: 8.00% → +5.23% (区间外) | 10.00% → +1.81% 未通过 | 12.00% → −0.67% (区间外) → 【稳定】
flip Δ±1pp: 9.00% → +3.36% 未通过 | 10.00% → +1.81% 未通过 | 11.00% → +0.48% 未通过 → 【稳定】
```

### A.4 Source register

| Data | Primary | Secondary |
|---|---|---|
| FY2022–FY2026 financials | SEC 10-K / EDGAR XBRL (CIK 900075) | Macrotrends; StockAnalysis |
| Q1 FY2027 | 10-Q (filed Dec 9, 2026); release Dec 1, 2026 | Grafa; Finviz; Yahoo/Barchart call summaries; Singju Post transcript |
| ACV deal | Copart 8-Ks (Sep 10, Oct 16, 2026); 10-Q Note 2 | Morningstar/Business Wire; Repairer Driven News; Insurance Journal |
| ACV 2025 results / 2026 guide | ACV release, Business Wire, Feb 23, 2026 | Digital Commerce 360 |
| Total-loss frequency | CCC Crash Course 2026 (Mar 31, 2026) | CCC mid-year update via Insurance Journal (Oct 19, 2026) / Repairer Driven News |
| CPRT P/E history | Macrotrends | Wisesheets; YCharts |
| Peers | Motley Fool quote pages (Dec 1–4, 2026); StockAnalysis income statements | Yahoo Finance; Morningstar; Fox Business; CompaniesMarketCap |
| Price, Treasury | StockAnalysis / Fidelity / StatMuse | Investing.com; TradingEconomics |
| Capital allocation, owner earnings, buybacks | [Copart-capital-allocation-20261218.md](Copart-capital-allocation-20261218.md) (SEC-based, tool-verified) | — |
| Governance, CEO option, votes, insider trades | [Copart-incentives-20261218.md](Copart-incentives-20261218.md) (DEF 14A, 8-K, Form 4) | — |

### A.5 Release gates

```text
Gate 1 — report_audit.py extract (seed 20261218, 15% sample = 30 of 253 data points) → verdict:
  抽检总数: 30 | 通过: 30 | 警告: 0 | 不通过: 0 | 待补证: 0 → 【准出】
  Fixes made during the spot-check: FY2026 growth +0.4% → +0.41%; ACV share ~15% → ~15.3%;
  52-week low corrected to $25.72 intraday (closing low $26.27); peer operating margins corrected
  (OPENLANE ~11–15%, RB Global ~16–17%; the Dec 16 report showed ~17% for both).
Gate 2 — final terminal_value.py audit on the published parameters (USD, r 10%, ROIC 18%, g 2/3/4%, β 1.0):
  【准出】 exit code 0 (one C3 warning: EV battery yard rules unmodeled → §7.7)
```
