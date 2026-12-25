# The Hershey Company (NYSE: HSY) — Four-Master Investment Research Report

**Framework**: Warren Buffett · Charlie Munger · Duan Yongping · Li Lu
**Report date**: December 20, 2026
**Data cut-off**: Share price at the December 18, 2026 close ($168.76). Latest filings: FY2025 Form 10-K (fiscal year ended 2025-12-31, filed 2026-02-17), FY2026 Q3 Form 10-Q (quarter ended 2026-09-27, filed 2026-10-29), Q3 earnings release (2026-10-29), 2026 proxy (DEF 14A, 2026-03-25), Built Brands merger 8-K (2026-12-03), Hershey Trust Form 4s through 2026-12-16. **FY2026 Q4 is not reported yet** (expected around February 2027, based on the FY2025 timing).
**Currency**: USD for all figures (native SEC reporting currency). Cocoa prices are in USD per tonne or per pound as stated. No currency conversion in this report.
**Fiscal year**: calendar year.
**Companion report**: `reports/Hershey/Hershey-quality-screen-20261220.md` (7-metric quality screen: clean pass).
**Disclaimer**: For study and research only. Not investment advice.

---

## Summary in Five Lines

1. **Price**: $168.76, 29.5% below the 52-week high ($239.48) and 8.1% above the 52-week low ($156.16). Market cap $33.92B. **19.5x** FY2026 adjusted EPS guidance (midpoint $8.66), **17.9x** FY2027 consensus ($9.44), dividend yield 3.44%.
2. **The cocoa shock is passing (fact)**: FY2025 adjusted EPS fell 32.7% to $6.31. FY2026 guidance is +36% to +38.5% ($8.58–8.74). Q3 2026 adjusted gross margin was 42.7%. **But volume is breaking (fact)**: in North America Confectionery, price was +14 / +13 points and volume/mix −10 / −11 points in Q2 / Q3 2026, and Hershey lost U.S. candy share in every quarter of 2026.
3. **Valuation (tool-verified, estimates)**: 3-year probability-weighted value **$191.6** (base $200.7); expected total return about **7.5% a year** with dividends. The price implies a long-run return of about **7.1–7.5%** (reverse DCF). The 10-year stress test at r = 10% gives an expected IRR of **2.45%**: it **fails at r = 9%, 10% and 11%** (stable, not sensitive) and passes only near **$100**.
4. **Core question (uncertain)**: Is the 2026 volume drop price elasticity that reverses as cocoa costs fall (management's view), or the start of a structural decline (GLP-1 drugs, SNAP candy bans, private label, premium brands)? The data cannot settle this yet. A new CEO (Aug 2025) and CFO (Sep 2026) are also paying **$2.8B (about 16x EBITDA)** for Built protein bars, in a category where Hershey's two earlier bets did not meet the company's own hurdles.
5. **Decision**: **Watch at $168.76.** This is a wonderful business at about a fair price, with no margin of safety. Starter position (≤3%) at **≤$140**. Cap 5% at ≤$120 with evidence of volume recovery. A normal cap (8%) only at **≤$100**, where the 10-year test passes. Holders: **hold, do not add above $140.**

---

## Pre-Step: AI Research Bias Self-Awareness

### 1. Information Richness Rating: **Grade A (Rich)**

| Item | Assessment |
|---|---|
| Rating | **Grade A** |
| Why | Listed for decades; 20+ years of SEC filings with XBRL; 22 sell-side analysts on consensus (Yahoo / StockAnalysis); Investor Day (2026-03-31) with a long-term algorithm; Circana and NielsenIQ category data appear in trade press; long governance history in the public record. |
| AI research trap | Consensus is strong. An AI can repeat the "iconic brand, pricing power, cocoa recovery" story that the market already prices. |
| Counter-strategy | Focus on the reverse questions: why do smart people not buy at $169? What is the market missing? This report tests the pricing-power claim against the 2026 volume data, checks the acquisition record against the company's own hurdle scorecard, and anchors the bear case on absolute earnings, not on the recent price. |

### 2. AI Research Limitations Statement

- **Sources**: SEC EDGAR (10-K, 10-Q, 8-K, DEF 14A, Forms 4, XBRL company facts), Hershey earnings releases and Investor Day slides, StockAnalysis.com and Yahoo Finance (second sources), Circana / NielsenIQ / NCA data as cited in trade press, U.S. Treasury yield data, Trading Economics (cocoa), Berkshire Hathaway letters and a Buffett lecture transcript, and the repository's Duan Yongping and Li Lu archives. macrotrends.net returned HTTP 403 for every page, so StockAnalysis / Yahoo / SEC replace it as sources.
- **No first-hand data**: no store checks, no retailer interviews, no consumer surveys.
- **Timing gap**: Q4 2026 (Halloween sell-through and holiday season) is not reported. Q4 buybacks are not disclosed.
- **Single-source or unverified items** (marked in the text): short interest (sources conflict: 6.3% vs 13.5% of float), analyst price targets, Morningstar fair value ($210, date unknown), total U.S. chocolate share (36%), Built's EBITDA margin (CEO statement only), peer multiples for Nestlé / Hormel / Smucker / Campbell's.
- **Unmodelled risk**: a forced sale or major governance change driven by the Hershey Trust is not in the valuation (see "Limitations").

### 3. Bias Self-Check

- [x] **Certainty from the business or from data volume?** Both, and they point in different directions. The data on the past is rich and shows a strong business. The data on 2027–2030 volume is thin. Certainty about the brand: high. Certainty about the volume trend: low.
- [x] **Halve the data — does the conclusion change?** With only the 10-year income statement and today's price, the conclusion is the same: high-quality earnings, priced at about 19x normalized EPS, which is fair, not cheap.
- [x] **Same as consensus?** Partly. Most analysts say Hold (Benzinga, Aug 2026: 5 Buy / 11 Hold; single source). This report agrees on "not cheap" but puts more weight than most on the Q2–Q3 2026 volume data and on the Built price.
- [x] **Is a good business with thin data under-rated?** Not applicable (Grade A). The opposite risk applies: a famous brand can be over-rated because its history is so well documented (narrative bias). See Module 4.

---

## Module 1: Data Collection and Cross-Validation

All key data passed `tools/financial_rigor.py` cross-validation (all deviations ≤ 0.74%). Logs are in the Appendix.

### 1.1 Market Snapshot (as of 2026-12-18 close)

| Item | Value | Source / note |
|---|---:|---|
| Share price | $168.76 | StockAnalysis; Yahoo Finance (same) |
| 52-week range | $156.16 – $239.48 | StockAnalysis; Yahoo Finance |
| Shares outstanding | 200,980,389 (Common 146,366,875 + Class B 54,613,514) | 10-Q cover, 2026-10-26; StockAnalysis 200.98M. Yahoo shows 146.37M (Common only) |
| Market cap | **$33.92B** (calculated $33,917.5M) | StockAnalysis $33.92B; companiesmarketcap $33.91B; tool deviation 0.01–0.02% |
| Net debt (2026-09-27) | $4.45B (debt $5.13B − cash $0.68B, excluding leases) | 10-Q |
| Enterprise value | $38.37B (excluding $0.30B of operating leases) | Calculated; StockAnalysis $38.67B and Yahoo $38.68B include leases |
| Pro forma net debt after Built | about $7.25B (estimate) | $2.8B cash price, funded with cash and short-term borrowings (8-K) |
| 10-year U.S. Treasury | 4.98% | U.S. Treasury daily par yield; Advisor Perspectives |

### 1.2 Ten-Year Income History (USD M; EPS and DPS in USD)

| FY | Net sales | Growth | Gross margin | Op. margin | Net income | Net margin | Diluted EPS | Adjusted EPS | DPS (Common) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2016 | 7,440.2 | — | 42.60% | 16.87% | 720.0 | 9.68% | 3.34 | 4.41 | 2.402 |
| 2017 | 7,515.4 | 1.01% | 45.98% | 17.48% | 783.0 | 10.42% | 3.66 | 4.69 (restated) | 2.548 |
| 2018 | 7,791.1 | 3.67% | 45.89% | 20.84% | 1,177.6 | 15.11% | 5.58 | 5.36 | 2.756 |
| 2019 | 7,986.3 | 2.51% | 45.36% | 19.98% | 1,149.7 | 14.40% | 5.46 | 5.78 | 2.990 |
| 2020 | 8,149.7 | 2.05% | 45.42% | 21.87% | 1,278.7 | 15.69% | 6.11 | 6.29 | 3.154 |
| 2021 | 8,971.3 | 10.08% | 45.13% | 22.78% | 1,477.5 | 16.47% | 7.11 | 7.19 | 3.410 |
| 2022 | 10,419.3 | 16.14% | 43.18% | 21.70% | 1,644.8 | 15.79% | 7.96 | 8.52 | 3.874 |
| 2023 | 11,165.0 | 7.16% | 44.76% | 22.94% | 1,861.8 | 16.68% | 9.06 | 9.59 | 4.456 |
| 2024 | 11,202.3 | 0.33% | 47.32% | 25.87% | 2,221.2 | 19.83% | 10.92 | 9.37 | 5.480 |
| 2025 | 11,692.6 | 4.38% | 33.55% | 12.33% | 883.3 | 7.55% | 4.34 | 6.31 | 5.480 |
| **TTM (Q3 2026)** | **12,258.0** | — | **41.95%** | **20.77%** | **1,793.6** | **14.63%** | **8.84** | **8.60** | 5.808 (current rate) |

- Sources: SEC XBRL company facts (latest restated values); Q4 earnings releases FY2016–FY2025 (adjusted EPS); 10-Ks (DPS). StockAnalysis agrees within 0.1% on FY2021–FY2025 sales and net income.
- Net sales CAGR FY2016–FY2025: **5.15%** (includes acquisitions). Adjusted EPS CAGR FY2016–FY2023: 11.74%; FY2016–FY2026E: 6.98%.
- **GAAP gross margin includes commodity-derivative mark-to-market**. FY2024 (47.32%) was helped by gains; FY2025 (33.55%) included $491M of losses. Company adjusted gross margin was 37.2% in FY2025 vs 44–45.5% historically (Investor Day).
- The FY2018 step-up in net margin coincides with the U.S. corporate tax cut (35% → 21%).

### 1.3 Cash Flow and Capital Returns (USD M)

| FY | Operating cash flow | Capex | FCF | Dividends paid | Buybacks | Buyback avg price (calc) |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 2,082.9 | 495.9 | 1,587.0 | 686.0 | 457.9 | ~$159 |
| 2022 | 2,327.8 | 519.5 | 1,808.4 | 775.0 | 389.0 | ~$213 |
| 2023 | 2,323.2 | 771.1 | 1,552.1 | 889.1 | 264.9 | ~$235 |
| 2024 | 2,531.6 | 605.9 | 1,925.7 | 1,084.8 | 494.2 | ~$197 |
| 2025 | 2,277.4 | 454.6 | 1,822.7 | 1,085.3 | **0** | — |
| **TTM Q3 2026** | **2,565.4** | **443.1** | **2,122.3** | 1,130.6 | 439.4 | ~$196 (9M 2026) |

- Sources: SEC XBRL; buyback average prices are calculated from share counts (management agent pack, from 10-Ks / 10-Qs). TTM FCF agrees with StockAnalysis ($2.12B, deviation 0.05%).
- 9M 2026 buybacks: $200.0M under the program + $239.4M to offset shares issued for compensation. None in Q3. Remaining authorization about $770M.
- Dividend: $1.452 per quarter on Common ($5.808 per year), +6.0% declared 2026-02-04, after no increase in 2025. Payout = **67% of FY2026E adjusted EPS**. Policy: payout above 50% of diluted EPS; net leverage target about 2.0x (Investor Day).

### 1.4 FY2026 Quarter by Quarter and the Price/Volume Bridge

| Quarter | Net sales | GM GAAP / adjusted | Net income | GAAP EPS | Adjusted EPS | Organic growth | Price | Volume/mix |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4 2025 | 3,091.0 | 37.0% / 38.3% | 320.0 | 1.57 | 1.71 | +5.7% | +9 | −3 |
| Q1 2026 | 3,104.2 | 39.4% / 40.4% | 435.1 | 2.13 | 2.35 | +7.9% | +10 | −2 |
| Q2 2026 | 2,787.3 | 45.3% / 41.6% | 457.7 | 2.26 | 1.90 | +3.6% | +12 | −8 |
| Q3 2026 | 3,275.5 | 46.1% / 42.7% | 580.8 | 2.88 | 2.64 | +0.8% | +11 | −10 |

**North America Confectionery** (81% of sales): price / volume-mix FY2025 +6 / −2; Q1 2026 +12 / −4; Q2 +14 / −10; Q3 +13 / −11 (company releases; single source).

**FY2026 guidance** (2026-10-29, unchanged on 2026-12-03): net sales about +5% (about 2 points from LesserEvil), organic about +3%, reported EPS $8.00–8.26, adjusted EPS $8.58–8.74 (includes about $0.25 of tariff refunds), capex about $450M.
**FY2027 outlook** (Q3 call): "low double-digit earnings recovery" excluding the 2026 tariff refunds; sales growth in line with the long-term algorithm. Consensus FY2027 adjusted EPS **$9.44** (Yahoo, 22 analysts; WallStreetZen $9.58).

### 1.5 Segments (USD M)

| Period | NA Confectionery sales / margin | NA Salty Snacks sales / margin | International sales / margin |
|---|---|---|---|
| FY2024 | 9,118.6 / 32.3% | 1,135.7 / 17.6% | 948.0 / 11.8% |
| FY2025 | 9,479.7 / 26.3% | 1,271.3 / 19.0% | 941.6 / 0.4% |
| Q1 2026 | 2,489.9 / 31.8% | 350.1 / 9.8% | 264.2 / 5.8% |
| Q2 2026 | 2,173.6 / 32.5% | 387.8 / 16.1% | 225.9 / −2.3% |
| Q3 2026 | 2,656.5 / 35.8% | 392.7 / 12.1% | 226.4 / −13.3% |

- Segment margin = segment income / segment sales (before unallocated corporate costs and derivative mark-to-market).
- NA Confectionery segment margin was 34.2% in 2023 (Investor Day). Q3 2026 (35.8%) is back above that level.
- International lost money in Q2–Q3 2026 (volume −14% in Q3).

---

## Module 2: Business Essence — Duan Yongping ("The Right Business")

### 2.1 One-Sentence Definition

**Hershey rents a permanent place in American rituals — Halloween, Easter, s'mores, the checkout lane — and charges a toll on each visit, while it buys cocoa and sugar at commodity prices.**

### 2.2 Business Model Canvas

| Element | Hershey |
|---|---|
| Product | Mainstream chocolate and candy (Reese's, Hershey's, Kit Kat under a U.S. license from Nestlé, Ice Breakers, Twizzlers); salty snacks (SkinnyPop, Dot's Pretzels, Pirate's Booty, LesserEvil); protein bars (ONE, Fulfil; Built pending) |
| Revenue type | Repeat, habit-driven, low ticket. Seasons are 63.2% of U.S. chocolate and candy dollars; Halloween alone 18.4% (NCA). About one-third of NA Confectionery sales are seasonal (trade press, single source) |
| Hardware vs software vs platform | Physical branded goods; no software or platform element |
| Customers | Retailers and distributors. 27% of 2025 sales went to McLane, the main distributor to Walmart (10-K) |
| Inputs | Cocoa (about 70% from West Africa), sugar, dairy, peanuts, packaging |
| Capital intensity | Low: capex about 4% of sales (target); FCF has exceeded net income in every year FY2021–FY2025 |

### 2.3 Profitability vs Peers (TTM, StockAnalysis unless noted)

| Company | Operating margin | Revenue growth (TTM) | Note |
|---|---:|---:|---|
| **Hershey** | **20.8%** (GAAP calc; SA 21.2%) | +6.7% | Cocoa recovery year |
| Mondelez | 14.6% | +6.0% | Global chocolate + biscuits |
| Lindt & Sprüngli | 16.4% (FY2025 EBIT) | +4.3% (H1 2026 organic) | Premium chocolate |
| Nestlé | 15.5% | −2.3% | Single source |
| PepsiCo | 16.1% | +6.4% | Frito-Lay is the salty-snack leader |
| General Mills | 14.5% | −3.6% | |
| Smucker | 18.0% | +3.8% | Single source |

**Why Hershey's margins are high (fact + interpretation)**: In a normal cocoa year Hershey's gross margin is 44–47% and its operating margin 21–26%, the best in this group. Interpretation: the margin comes from scale in one dense market (U.S.), brand-driven checkout and seasonal shelf space, and a low-cost mainstream product that sells at high volume. It is **not** protection from input costs: in FY2025 the operating margin fell to 12.3%.

### 2.4 Operating Leverage (Fact)

- FY2023 → FY2024: sales +0.3%, GAAP operating profit +13.2% (helped by derivative gains).
- FY2024 → FY2025: sales +4.4%, GAAP operating profit −50.3% (cocoa + derivative losses).
- TTM Q3 2026: sales +4.8% vs FY2025, operating profit +76.6%.
- Conclusion: Hershey's operating leverage is to **input costs**, not to volume. Fixed costs are a smaller part of the story than cocoa.

### 2.5 Duan-Style Questions

**What is good about this business?** Customers do not compare prices on a $2 bar the way they compare on a TV. The purchase is a habit or a ritual, and the brand is the ritual. **In one sentence**: a low-capital toll on American treats.

**What is not good?** The core category does not grow in units (U.S. confectionery units fell for the 4th year in 2025, NCA). Growth must come from price, from mix, or from acquisitions, and acquisitions cost capital that the core business does not need.

> Duan Yongping (translated): finding companies with pricing power is very important; understanding **why** they have it is also very important, otherwise a few market swings will keep you awake. — Xueqiu, 2020-10-09 (`reports/段永平/段永平雪球全量原发言.md`, entry 2894)

Why Hershey has pricing power: habit, ritual and shelf space — not a better product than Lindt or Ferrero. That is why the 2026 volume data (Module 3) matters: it tests the habit at a new price level.

---

## Module 3: Moat Assessment — Warren Buffett

### 3.1 Five Moat Tests

| Moat type | Evidence | Rating |
|---|---|---|
| **Brand / pricing power** | Realized price in NA Confectionery: +8.1% (FY2022), +9.0% (FY2023), ~+4% (FY2024), ~+6% (FY2025), +12 to +14 points (Q1–Q3 2026). Cumulative about **+30% through FY2025 and about +47% including 2026 YTD** (estimate, simple compounding). Revenue still grew in every 2026 quarter. **But**: volume/mix −10 / −11 points in Q2 / Q3 2026; CMG share −59 bp (2024), −10 bp (2025), down every quarter of 2026. | ★★★★ |
| **Switching costs** | None for the consumer. Retailers depend on Hershey for seasonal programs (Hershey had 36.1% of Halloween 2025 retail dollars, Circana via Hershey), but this is not a contractual lock-in. | ★ |
| **Network effects** | None. | ★ |
| **Scale** | No. 1 in U.S. chocolate bars: ~38% of box/bag/bar 3.5 oz ($7.7B segment) and ~55% of snack size ($1.5B) (Circana via Snack & Bakery, 52 weeks to 2025-05-18; shares calculated from dollar figures). 15 plants, 74% of capacity in the U.S.; a new Reese's plant opened in April 2025. Scale gives low unit cost and checkout presence, but no protection from cocoa prices. | ★★★★ |
| **Technology / patents** | Recipes and manufacturing know-how; R&D only $61.7M in 2025 (0.5% of sales). The Kit Kat U.S. license is a contract and **reverts to Nestlé on a change of control** (CNBC, 2016). | ★★ |

**Overall moat: ★★★★ — wide, but narrowing at the edges.** Morningstar rates HSY wide-moat (opinion; fair value $210, date unknown, snippet only).

### 3.2 Moat Trend

**Past 5 years (fact)**:
- Wider: salty snacks scale (Dot's 23% of the $2.7B pretzel category; salty segment +11.9% in FY2025 with volume +8%; share +40 bp in 2025).
- Narrower: U.S. CMG share fell in 2023, 2024, 2025 and every quarter of 2026. Private label grew 17.2% in bars vs Hershey +0.4%. NielsenIQ 2025: super-premium chocolate +16.7%, premium +9.8%, mainstream (54.6% of the market, where Hershey sits) +3.8% with falling units.

**On the other hand (fact)**: the volume loss is not Hershey-only. Lindt, the premium leader, reported H1 2026 organic growth of 4.3% with price +11.8% and volume/mix −7.5% (Vermögenszentrum; FoodBusinessMEA). Part of Hershey's 2026 volume drop is industry-wide elasticity to cocoa-driven price increases.

**Next 5 years (estimate)**: the brand position in U.S. mainstream chocolate stays. The risk is a **barbell squeeze**: premium brands take the "treat" occasion, private label takes the price-sensitive buyer, and GLP-1 users buy fewer units. The moat protects margins better than it protects volume.

### 3.3 Buffett-Style Questions

> Warren Buffett, on the Hershey bar test: when the store has no Hershey bar, "you just go across the street and buy a Hershey bar." He called that a good business. — Notre Dame lectures, spring 1991 (transcript lightly edited by Whitney Tilson, rbcpa.com PDF)

**Will this moat exist in 10 years?** Very likely yes for the brands; less certain for the units. The 2026 data is the first hard test of the "across the street" claim at today's prices: after +13–14 points of price, about one in ten units did not cross the street. Revenue still rose, so the toll holds; the number of toll-payers is falling.

**What could destroy it?** Not a competitor alone. A combination: fewer units per household (GLP-1), fewer purchase channels (SNAP bans), and a slow move of the occasion to premium or "permissible" snacks. Each is gradual; together they compound.

---

## Module 4: Inversion and Risk List — Charlie Munger ("Invert, Always Invert")

### 4.1 Paths to Failure

| # | Path | Probability (estimate, 3–5 years) | Impact | Evidence |
|---|---|---:|---|---|
| 1 | **Structural volume decline**: GLP-1 + health trend + SNAP bans; units fall 2–4% a year and price cannot fully offset | 30% | High | Q2–Q3 2026 volume −10/−11 in NA Confectionery; Cornell/Numerator: GLP-1 households cut grocery spending 5.3% within 6 months, sweets fell by amounts similar to savory snacks (~−10%); Lindt cites Circana: GLP-1 households = 17.5% of chocolate sales (snippet only) |
| 2 | **Cocoa re-spike** | 20–25% | High but temporary | Cocoa $5,575/t (2026-12-18), down from ~$12,906 (Dec 2024 record) but still far above pre-2023 levels; StoneX forecasts a 64k t deficit for 2026/27; Côte d'Ivoire farmgate price cut 57% to CFAF 1,200/kg (inference: this can reduce farm investment and future supply) |
| 3 | **Built Brands fails** (as ONE and RXBAR did) | 25–30% | Medium: a $1–2B impairment = 3–6% of market cap | ONE ($402M, 2019) and Lily's ($427M, 2021) are not marked as meeting hurdles on Hershey's own Investor Day slide; Hershey bar share is 2.3% after 7 years; Kellogg's RXBAR ($600M, 2017) flattened after year 1 |
| 4 | **Share loss to private label and premium** | 30% | Medium | Private label +17.2% vs Hershey +0.4% in bars; premium tiers grow 2–4x faster than mainstream |
| 5 | **Execution failure** under a new team (CEO, CFO, supply chain head, both U.S. segment presidents changed 2024–2026) | 15% | Medium | Hershey's ERP failed in 1999 (~$100M of Halloween orders lost) and the 2024 go-live cut Q2 2024 sales by about 9 points |
| 6 | **Leverage** | <5% | Low | Net debt/EBITDA 1.44x now; about 2.2–2.35x pro forma for Built (estimate); interest cover 12.8x in 9M 2026 |
| 7 | **Food safety (heavy metals), recall** | <5% (tail) | Medium | Most 2023 claims dismissed; no 2026 rulings found |
| 8 | **Trust-driven governance event** | Not estimated | Two-sided | Trust holds ~78% of votes; it blocked sales in 2002 and 2016 and rejected a Mondelez approach in Dec 2024 (Bloomberg, unnamed sources) |

**SNAP in numbers (estimate)**: Numerator estimates up to $300M of lost U.S. candy sales in 2026 (0.7% of the $42.5B MULO+C category). At Hershey's share of about one-third, that is roughly $100M, or **about 0.9% of Hershey's sales**. Small alone, but it adds to path 1. 18 states had USDA waivers by Feb 2026; a federal judge struck down five states' waivers (appeal status not verified).

### 4.2 Historical Analogies (fact; the fit to Hershey is opinion)

| Analogy | What happened | Lesson for Hershey |
|---|---|---|
| **Altria (cigarettes)** | 2025 cigarette volume −10%, yet smokeable adjusted operating income +1.3% on price (10-K) | A brand can grow profit for decades while units fall — **if** the customer has no substitute. Hershey's customer has many substitutes; candy is not nicotine. |
| **Kraft Heinz (2019)** | $15.4B write-down, dividend cut by about one-third, stock −27% in one day | Brands decay when a company cuts brand investment and buys growth with debt. Hershey's leverage is far lower; the watch item is Built-funded debt. |
| **Philadelphia soda tax** | Taxed-drink volume −38% net of cross-border shopping (JAMA) | Policy can cut sugary-product volume fast. SNAP bans are narrower than a tax but point the same way. |
| **See's Candies (Berkshire)** | Pounds sold grew only ~2% a year from 1972 to 2007, yet it produced extraordinary returns (Berkshire 2007 letter) | A no-growth chocolate category can still be a dream business — if the owner does not reinvest the cash at low returns. |

### 4.3 Multidisciplinary Check and Biases

- **Elasticity (economics)**: Price elasticity rises when price moves outside the "habit band". Q1 2026 (+12 price, −4 volume) vs Q2–Q3 (+13–14 price, −10–11 volume) is consistent with crossing that band. Uncertain: whether the band resets upward over time.
- **Competitive game theory**: Mars, Ferrero and Lindt face the same cocoa costs. When cocoa falls, the first firm to promote takes share. Hershey says "pricing remains rational" (CEO, Oct 2026 — opinion). PepsiCo cut some snack prices 15% in Feb 2026 — a sign that the salty category is already in a price war.
- **Narrative bias**: "Iconic American brand" makes the stock feel safe. The quality screen and Module 2 confirm quality, but quality is not price.
- **Anchoring**: The 52-week high of $239.48 makes $168.76 feel cheap. Against FY2027E EPS it is 17.9x; against FY2016–FY2020 adjusted P/E (20.0–25.4x) it is low; against a 10% discount rate it is fair (Module 7).
- **Survivorship**: Buffett notes that many once-important boxed-chocolate brands disappeared (2007 letter). Hershey survived; its survival is not proof that every brand in its portfolio will.

### 4.4 The Bear Case (strongest form)

Hershey sells mainstream chocolate in a category whose units have fallen for four years. It raised realized prices by roughly 47% since 2022 (estimate), and volume is now falling at double-digit rates. GLP-1 drugs, SNAP bans and private label hit the mainstream buyer hardest. As cocoa falls, retailers and rivals will push for promotions, so margins will not fully return to the FY2023–FY2024 peak. Meanwhile, a new management team is spending $2.8B (about 16x EBITDA, about 5.6x sales) on protein bars, where its two earlier deals failed its own hurdles, and the company bought back stock at $197–$235 in 2022–2024 that now trades at $169. At 19.5x earnings, the stock prices a recovery that is not proven. (Jefferies: Hold, $170, Dec 2026 — opinion, snippet only.)

**Against the bear case (fact)**: FY2026 adjusted EPS guidance was raised twice; Q3 2026 adjusted gross margin was 42.7% (+1,090 bp); salty snacks are gaining share; FCF ($2.12B TTM) covers the dividend 1.9x.

### 4.5 Munger-Style Questions

> Charlie Munger, quoting Jacobi: "Invert, always invert." — Harvard School commencement speech, 1986-06-13 (transcript, jamesclear.com)

**Where am I most likely wrong?** On the volume trend. If the Q2–Q3 2026 drop is mostly elasticity that reverses as list prices stop rising (management's view), the base case is too cautious and the bull case (+57%) gets more weight.

**Why do smart people not buy?** Three reasons in the data: (1) the volume trend; (2) a capital-allocation record with two China / snack write-offs and two protein / better-for-you deals below hurdle, now followed by the largest deal since 2018; (3) the price gives a long-run return of about 7–7.5% (reverse DCF), which is not enough for a 10% hurdle.

---

## Module 5: Management — Duan ("The Right People") + Buffett (Integrity)

### 5.1 People

| Role | Person | Facts |
|---|---|---|
| CEO | **Kirk Tanner** (57), since 2025-08-18 | CEO of Wendy's (Feb 2024–Jul 2025); about 30 years at PepsiCo, last as CEO of PepsiCo Beverages North America (2019–2024). Owns 2,000 shares, bought in the open market at ~$185.46 on 2025-11-21 (~$0.37M). |
| Previous CEO | Michele Buck (2017–2025) | Retirement announced 2025-01-10. Retention bonus $8.5M. Sold 108,370 shares for ~$19.2M (May–Jul 2025). |
| CFO | **Dave Hulays**, since 2026-09-02 | At Hershey since 2012. Predecessor Steven Voskuil retires Q1 2027. |
| Chair | Maria Kraus (independent) | Also chairs Hershey Trust Co. and Milton Hershey School. Since 2026-02-25 the board can elect a chair only with the Trust's agreement. |
| Turnover 2024–2026 | — | CEO, CFO, Chief Supply Chain Officer, President U.S. Confection, President Salty Snacks, and the President U.S. hired in Feb 2025 (left May 2026). Employees: 17,550 full-time at end-2025, down from 18,650 in 2023. |

### 5.2 Key Decisions

| Date | Decision | Amount | Result | Score |
|---|---|---|---|---|
| Sep 2014 | Bought 80% of Shanghai Golden Monkey (China) | $379.7M | $280.8M goodwill write-off (2015), $208.7M write-down (2017), sold 2018 | ★1 |
| Mar 2015 | Bought Krave (meat snacks) | $220M + earn-out | $100.1M write-down (2019); sold 2020 for immaterial proceeds | ★1 |
| Jun 2016 | Board (Trust-driven) rejected Mondelez at $107/share (~$23B) | — | Stock is $168.76 ten years later, plus dividends | Not scored |
| Jan 2018 | Bought Amplify (SkinnyPop) | ~$1.6B incl. debt (~18x EBITDA incl. synergies) | Tyrrells sold 2018; SkinnyPop "meeting hurdles" (company claim) | ★3 |
| Oct 2018 | Bought Pirate Brands | $423M | "Meeting hurdles" (company claim) | ★3 |
| Sep 2019 | Bought ONE Brands (protein bars) | $402M | **Not** marked as meeting hurdles; bar share 2.3% | ★2 |
| Jun / Dec 2021 | Lily's; Dot's Pretzels + Pretzels Inc. | $427M; $894M + $305M | Lily's **not** meeting hurdles; Dot's 23% of pretzels, meeting hurdles | ★3 (blended) |
| 2022–2024 | Buybacks | $1.15B at ~$197–$235 avg | All above today's $168.76; Hershey also bought 1.0M shares from the Trust at $239.91 (2023) | ★2 |
| Feb 2024 | Advancing Agility & Automation program | $200–250M cost | Run-rate savings target raised from $300M to ~$400M | ★4 |
| Apr 2024 | ERP go-live | — | Retailer destocking cut Q2 2024 organic sales by ~9 points | ★2 |
| 2025 | Cocoa response: price up, buybacks stopped, dividend flat | — | FY2025 adjusted EPS beat first guidance; FY2026 guidance raised twice | ★4 |
| Nov 2025 | Bought LesserEvil | $769M + up to $200M earn-out | Too early | Not scored |
| Dec 2026 | Agreed to buy Built Brands | $2.8B (~$2.3B net of tax benefits) + up to $400M earn-out | ~$500M 2026 sales, +17%; mid-30s% EBITDA margin (CEO) → ~16x EBITDA (Jefferies; estimate $2.8B / ~$175M). Accretive in year 1 (company; size not given) | Pending |

**Capital allocation summary (fact + interpretation)**: The core business is excellent at turning sales into cash. The record of **reinvesting** that cash outside the core is mixed: of nine notable deals since 2014, two were written off, two are below hurdle by the company's own scorecard, and two are too new to judge.

### 5.3 Compensation and Alignment

- **CEO 2025 pay**: $16.81M, 87% equity (includes $11M one-time sign-on awards). Annual target: salary $1.25M, bonus 180% of salary, LTI $9M (~65% PSUs).
- **Annual bonus metrics**: net sales 50%, adjusted EPS 25%, EBIT margin 25%, ± market-share modifier up to 10%. FY2025 payout 165.19% of target. **For bonus purposes, EPS was adjusted to remove tariff costs** ($6.65 vs the $6.31 adjusted EPS reported to shareholders).
- **PSUs**: 3-year relative TSR (34%) + one-year adjusted EPS growth and FCF/sales goals. The 2023–2025 cycle paid 70.27% (EPS CAGR −8.2% vs an 8.5% target).
- **Interpretation (opinion)**: 50% weight on net sales rewards growth by acquisition, whatever the return. No ROIC metric. Munger's lens applies: the incentive points toward more deals like Built.
- **Say-on-pay**: 2025 — about 72% support from Common holders (low), >95% with Class B. 2026 — 96.6% combined; about 79.5% of non-Trust Common holders (estimate).
- **Insider alignment**: directors and officers hold less than 1% each. The real owner is the **Hershey Trust** (Milton Hershey School): 79.0% of votes and 28.0% of economic ownership (proxy, Mar 2026). Since March 2026 the Trust has sold 1.92M shares for ~$348M (avg ~$181) to diversify, and converted 2.0M Class B shares on 2026-12-14 (now ~78.3% votes / ~27.3% economic, estimate).

### 5.4 Guidance Record

| Year | First guidance | Actual | Verdict |
|---|---|---|---|
| 2024 | Sales +2–3%, adjusted EPS ~0% | Sales +0.3%, adjusted EPS −2.3% | Missed; cut twice |
| 2025 | Sales ≥2%, EPS down mid-30s% | Sales +4.4%, adjusted EPS −32.7% | Beat |
| 2026 | Sales +4–5%, EPS +30–35% | 9M adjusted EPS +49.1%; guidance +36–38.5% | Raised twice (full year pending) |

### 5.5 Duan-Style Question

**If the CEO retires, can the company keep its competitiveness?** Yes for the brands — they survived three CEOs in ten years and a 1999 ERP failure. The CEO matters mostly for **capital allocation**. Tanner is a PepsiCo-trained operator (Frito-Lay's model of salty-snack scale is his background); his first large decision is Built. Judgment on him: too early; the evidence will be Built's returns and 2027 volume.

---

## Module 6: Industry and Civilization Trend — Li Lu

### 6.1 Is There a Civilization-Level Shift?

> Li Lu (translated): the core of "Civilization 3.0" is free-market economics plus modern technology, which produce continuous compound growth. — `reports/李录/李录演讲与访谈合集.md`, section 2 (from *Civilization, Modernization, Value Investing and China*, 2020)

- **No paradigm shift helps Hershey.** Confectionery is a mature 2.0/3.0-era product: demand grows with population and income, not with technology.
- **One technology may hurt it**: GLP-1 drugs are a real 3.0-era change in appetite. Household use was about 16% by mid-2024 (Cornell/Numerator). About one-third of users stopped, and their candy spending then rose (same study). Hershey says users still buy small portions and more mints (Ice Breakers +8% in Q1 2026; CEO opinion).
- **Historical analogy**: closer to sugary soft drinks after 2010 (health pressure, taxes, portion control, a move to "better-for-you" lines) than to any technology revolution. Coca-Cola's answer was smaller packs and price per ounce; Hershey's answer is "permissible snacking" (salty, protein) and seasonal pricing.

### 6.2 TAM and Hershey's Position

| Market | Size | Growth | Hershey |
|---|---|---|---|
| U.S. confectionery (all outlets, 2025) | $55B | Euromonitor: $62.2B by 2030 (~2.5%/yr) | NA Confectionery $9.48B net sales (manufacturer basis) |
| U.S. confectionery (MULO+C, 2025) | $42.5B | +5.3% in dollars; units down 4th year | ~38% of bars, ~55% of snack size, 36.1% of Halloween |
| U.S. chocolate (MULO+C, 2025) | $23.3B | +6.7% $, −1.5% units | No. 1 |
| U.S. salty snacks | $44.5B | — | $1.27B; aims for No. 2 (CEO opinion) |
| U.S. nutrition/protein bars | ~$6B (Hershey estimate, snippet only) | ~+10%/yr over 3 years | 2.3% share → 11.7% with Built |
| Global chocolate (2025) | $127–141B | 4.2–4.9%/yr (Grand View; MarketsandMarkets) | International $0.94B, loss-making in Q2–Q3 2026 |

**Value-chain position**: a branded manufacturer between a concentrated commodity supply (about 70% of cocoa from West Africa) and a concentrated retail channel (27% of sales via McLane to Walmart). Hershey has pricing power downstream (consumers) but none upstream (cocoa). **Customer concentration**: high (one distributor = 27%). **Supplier concentration**: high (one region = 70% of cocoa). **Regulation**: EU Deforestation Regulation applies from 2026-12-30 (mostly affects International); U.S. tariffs on cocoa were removed (Nov 2025), and the Supreme Court ruling of 2026-02-20 led to tariff refunds (~$0.25/share in 2026).

### 6.3 Li Lu-Style Question

**Twenty years from now, is this the Standard Oil of its era or a 3Com?** Neither. It is more like a toll road on a quiet highway: traffic does not grow much, the toll rises with inflation, and the road is very hard to copy. The 20-year risk is not that a competitor builds a new road; it is that fewer people make the trip (GLP-1, health policy). Trend rating: ★★.

---

## Module 7: Valuation and Margin of Safety — Buffett ("Intrinsic Value") + Duan ("The Right Price")

### 7.1 Current Pricing (tool-verified, price $168.76)

| Metric | Value | Basis |
|---|---:|---|
| P/E (TTM, GAAP) | 19.09x | EPS $8.84 (includes derivative mark-to-market gains and tariff refunds) |
| P/E (TTM, adjusted) | 19.62x | Adjusted EPS $8.60 |
| P/E (FY2026E) | **19.49x** | Guidance midpoint $8.66 (consensus $8.68) |
| P/E (FY2027E) | **17.88x** | Consensus $9.44 |
| P/E on FY2023 peak adjusted EPS | 17.60x | $9.59 |
| P/B | 6.96x | BVPS $24.26 |
| P/FCF (TTM) | 15.98x | FCF/share $10.56; FCF yield 6.26% |
| EV/EBITDA (TTM, ex-leases) | 12.44x | EBITDA $3,083.8M (operating profit $2,545.9M + D&A $537.9M) |
| EV/Sales | 3.13x | |
| Dividend yield | 3.44% | $5.808 per year |

### 7.2 Reverse DCF: What Is Priced In?

Steady-state formula used in Module 7.5: P/E = (1 − g/ROIC) / (r − g), with ROIC = 15%.

- **At r = 10%**, the FY2026E P/E of 19.49x requires a **perpetual growth rate of 7.4%**. That is above the 4% USD cap and above Hershey's own long-term algorithm for EPS (6–8% from 2028), which includes buybacks. It is not credible as a perpetual rate.
- **At g = 3%** (about nominal U.S. GDP growth less a little), the price implies a long-run return of **7.1%** (on FY2026E EPS) to **7.5%** (on FY2027E EPS).
- **Interpretation**: the market prices Hershey as a bond-like compounder with an expected return of about 7–7.5%, roughly 2–2.5 points above the 10-year Treasury (4.98%). That is a fair return for a high-quality staple, but it is not a 10% return.

### 7.3 Three-Scenario Valuation (FY2026E → FY2029E, 3 years)

All parameters are **assumptions for scenario analysis, not data points**. Base EPS = FY2026 adjusted guidance midpoint $8.66 (includes ~$0.25 of one-off tariff refunds; underlying ~$8.41).

**Bear — anchored on absolute fundamentals**
- FY2029 net sales **$12.35B**: organic −1.5% a year (volume about −4%, price about +2.5%) on ~$12.3B FY2026E, plus Built at ~$0.6B with little growth.
- Adjusted net margin **13.0%**: between the FY2025 cocoa-trough level (11.0%, estimate: $6.31 × ~203.5M diluted shares / $11.69B) and FY2019 (~15%), lowered for Built interest and promotions.
- Adjusted net income **~$1.61B** → ~200M shares (buybacks only offset compensation; debt paydown first) → **EPS $8.03**.
- Exit P/E **14x**. Absolute basis: (a) low-growth packaged-food peers now trade at 10.4–13.6x forward (General Mills 10.4x, Campbell's 11.5x, Smucker 12.5x, Hormel 13.6x; median ~12x); (b) Hershey's lowest year-end GAAP P/E in 10 years is 15.4x (Q4 2024). 14x sits between "Hershey becomes ordinary packaged food" and Hershey's own floor.

**Base**
- FY2027 adjusted EPS **$9.40**: underlying $8.41 × 1.11 ("low double-digit recovery", Q3 call) = $9.34; consensus $9.44.
- Then **+6% a year** (bottom of the 2028+ algorithm of 6–8%, because volume is weak) → FY2029 EPS **$10.56**. Cross-check: net sales ~$14.1B (organic +3%/yr + Built ~$0.66B), implied net margin 14.8% (below FY2023's ~17.6%).
- Exit P/E **19x**: below Hershey's FY2016–FY2020 year-end adjusted P/E range (20.0–25.4x) because the 10-year Treasury is now 4.98% vs ~1–3% then; in line with Mondelez (18.4–19.1x) and Nestlé (18.3x).

**Bull**
- Cocoa keeps falling, adjusted gross margin returns to ≥45%, volume recovers, Built grows ~15% a year.
- FY2027 EPS $9.80, then +11% a year → FY2029 EPS **$12.07**; net sales ~$14.6B; implied net margin 16.0%.
- **Ceiling check (TAM)**: U.S. confectionery 2029 ≈ $60.7B retail × 35% share cap × 0.70 retail-to-manufacturer factor ≈ $14.9B; salty ≈ $50.1B × 5% × 0.70 ≈ $1.75B; bars ≈ $8.0B × 20% × 0.70 ≈ $1.1B; International cap ~$1.3B → ceiling **≈ $19.0B** (estimate; the share caps and the 0.70 factor are assumptions). Bull revenue $14.6B = **77% of the ceiling — below the 80% limit, passes, but close**.
- Exit P/E **22x**: lower half of the FY2016–FY2020 adjusted range (20.0–25.4x; median 24.2x), reduced for higher interest rates.

| Scenario | EPS growth/yr | FY2029E EPS | Exit P/E | 3-year price | Change | Probability (estimate) |
|---|---:|---:|---:|---:|---:|---:|
| Bull | +11.7% | $12.07 | 22x | **$265.5** | +57.3% | 20% |
| Base | +6.8% | $10.56 | 19x | **$200.7** | +18.9% | 55% |
| Bear | −2.5% | $8.03 | 14x | **$112.4** | −33.4% | 25% |
| **Probability-weighted** | | | | **$191.6** | **+13.5%** | plus ~$18.3 of dividends (estimate) |

- Expected 3-year total return: **+24.4%, about 7.5% a year** (estimate).
- Value today at a 10% hurdle (3-year target discounted + dividends): **base $165.9; probability-weighted $159.1**. At $168.76 the stock is about **2% above base value and 6% above weighted value**. There is no margin of safety.

### 7.4 Historical and Peer Valuation

**Hershey's own history**

| Window | P/E min / median / max | EV/EBITDA min / median / max | Source |
|---|---|---|---|
| 5 years (quarter-ends Q4 2021–Q3 2026) | 15.4x / 24.4x / 41.8x | 11.4x / 15.3x / 21.3x | StockAnalysis |
| 10 years (year-ends 2016–2025) | 15.4x / 27.0x / 41.8x | 11.4x / 16.9x / 21.0x | 10-K prices + StockAnalysis |
| FY2016–FY2020 year-end P/E on **adjusted** EPS | 20.0x – 25.4x (median 24.2x) | — | Calculated |
| **Today** | **19.5x FY2026E / 17.9x FY2027E** | **12.4x** | — |

GAAP P/E is distorted by derivative mark-to-market (FY2024 gain → low P/E; FY2025 loss → 41.8x). On adjusted EPS and on EV/EBITDA, Hershey is near the **bottom of its own 5–10 year range**. The relevant question is whether that range (set when the 10-year Treasury was 1–3%) still applies at 4.98%.

**Peers (2026-12-18; StockAnalysis / Yahoo)**

| Company | Forward P/E | EV/EBITDA | Revenue growth (TTM) | Dividend yield |
|---|---:|---:|---:|---:|
| **Hershey** | 18.2x / 17.8x | 12.3x / 12.7x | +6.7% | 3.44% |
| Mondelez | 19.1x / 18.4x | 14.0x / 14.3x | +6.0% | 3.30% |
| Nestlé (CHF) | 18.3x | 15.3x | −2.3% | 3.64% |
| PepsiCo | 16.5x / 15.8x | 12.2x / 11.8x | +6.4% | 4.25% |
| General Mills | 10.4x / 10.0x | 9.0x | −3.6% | 8.15% |
| Smucker | 12.5x | 9.3x | +3.8% | 3.57% |
| Hormel | 13.6x | 9.4x | −0.4% | 6.45% |
| Campbell's | 11.5x | 8.7x | −4.4% | 5.03% |

Hershey trades in line with the "quality staples" group (Mondelez, Nestlé, PepsiCo) and well above the "declining packaged food" group. The market still classes Hershey as quality. The bear case is a move from the first group to the second. Lindt's forward P/E: not found (both sources show a share-class unit error; Yahoo trailing P/E 26.1x).

### 7.5 Ten-Year Discounted Valuation (Position-Size Stress Test)

**Inputs (audit passed: C1 ✓ C2 ✓ C3 ✓, one warning)**

| Input | Value | Reason |
|---|---|---|
| Currency | USD | Same as cash flows |
| r | **10%** | Mid of the USD range 9–11.5%; 10-year Treasury 4.98% + ~5% equity premium. β = 1.0 (default) |
| ROIC (incremental, steady state) | **15%** | Implied incremental return FY2016–FY2024: adjusted EPS growth ex-tax-cut ~7.5%/yr ÷ ~50% retention ≈ **14.6%**; stock ROIC 15–22% (TipRanks, FY2022–FY2024, from the quality screen); lowered toward the implied value because new money goes into acquisitions at ~13–16x EBITDA (Built) |
| g (perpetual after year 10) | **1.5% / 2.5% / 3.5%** | USD cap 4%. Mature category: units flat to down, price with inflation |
| r − g | 8.5 / 7.5 / 6.5 pp | All ≥ 5 pp — no scenario is "reference only" |
| Exit P/E = (1 − g/ROIC)/(r − g) | **10.6x / 11.1x / 11.8x** | Formula only, no peer analogy |
| Discrete risks | Cocoa re-spike, GLP-1 volume loss, SNAP bans, Built impairment, cocoa tariffs → scenarios; West African multi-year crop failure, heavy-metal litigation / recall → tail tier; **Trust forced sale or governance change → not modelled** | C3 |

**Ten-year IRR (per-share basis; buybacks are in EPS; payout = today's dividend yield 3.44%)**

| Scenario | FY2029E EPS | FY2036E EPS | Exit P/E | 2036 value | 10-year IRR |
|---|---:|---:|---:|---:|---:|
| Bear (25%) | $8.03 | $8.91 (+1.5%/yr) | 10.6x | $94.5 | **−2.20%** |
| Base (55%) | $10.56 | $14.86 (+5%/yr) | 11.1x | $164.9 | **+3.21%** |
| Bull (20%) | $12.07 | $18.76 (+6.5%/yr) | 11.8x | $221.4 | **+6.19%** |
| **Expected** | | | | | **+2.45%** |

**Discount-rate flip test (`terminal_value.py flip`)**

| r | Expected IRR at $168.76 | Result |
|---|---:|---|
| 8% (outside range, reference) | +5.59% | Fail |
| 9% | +3.89% | Fail |
| **10% (base)** | **+2.45%** | **Fail** |
| 11% | +1.22% | Fail |
| 12% (outside range, reference) | +0.13% | Fail |

- **Result: fails at every r in the USD range (±2 pp and ±1 pp). Stable — not sensitive to the discount rate.** The conclusion does not depend on r.
- Expected 10-year IRR at other prices (r = 10%, same scenarios): $150 → 4.06%; $140 → 5.03%; $120 → 7.29%; **$100 → 10.14% (pass)**.
- **Why the gap is so large**: the formula's exit P/E at r = 10% is ~11x; the market pays ~19x. The market's implied discount rate is ~7–7.5% (7.2). The 10-year test is therefore mostly a statement about the discount rate the buyer accepts, not about Hershey's quality.

### 7.6 Valuation Divergence Reconciliation

| View | Role | Result |
|---|---|---|
| 3-year scenarios | **Pricing judgment** ("is it cheap?") | No. Base +18.9%; weighted +13.5% plus dividends ≈ 7.5%/yr; price ≈ base value at a 10% hurdle |
| 10-year stress test | **Position-size test**, not a veto | Fails at r = 9–11%; passes only near $100 |
| Modules 2–6 | Quality and certainty | Business ★★★★, moat ★★★★, management ★★★, trend ★★ |

**How the conclusion is formed**: The six dimensions say Hershey is a high-quality business with a wide moat, average-to-good management and a weak demand trend. The 3-year view says the price is about fair. The 10-year view says the price does not pay a 10% return on any reasonable steady-state assumption. These views agree on direction: **a good business at a fair price, not a cheap one**. The decision ("Watch; starter ≤$140; cap 3%") comes from all six dimensions. The 10-year test alone **only lowers the position cap** (from a normal 8% to 3% at $140 and 5% at $120); it does not by itself make the decision "avoid". Holders keep the stock because the 3-year base case is positive and the business quality is high.

**Buffett-style questions**: *If r is wrong by 2 points, does the conclusion flip?* No — it fails at 8% too (5.59%). *Does this conclusion buy the company or the discount rate?* At $168.76, a buyer is mainly accepting a ~7–7.5% expected return — a bet on the discount rate staying low. At ≤$100 a buyer would be buying the company.

---

## Module 8: Decision Memo

### 8.1 Six Dimensions

| Dimension | Conclusion | Confidence |
|---|---|---|
| Business quality (Duan) | ★★★★ — 44–47% gross margins in normal years, capex ~4% of sales, FCF > net income every year FY2021–FY2025, ritual-driven demand; but input-cost exposure (FY2025 operating margin 12.3%) and falling category units | High |
| Moat (Buffett) | ★★★★ — Wide: brand + scale + seasonal/checkout presence (~38% of bars, ~55% of snack size, 36.1% of Halloween). Narrowing at the edges: share lost every period 2023–2026, private label +17%, volume −10/−11 in Q2–Q3 2026 | Medium-high |
| Management (Duan + Buffett) | ★★★ — Good cost and pricing execution 2025–2026 (guidance raised twice); mixed deal record (2 write-offs, 2 below hurdle); buybacks at $197–$235; heavy turnover; new CEO's first big deal is $2.8B at ~16x EBITDA; bonus 50% on net sales, no ROIC metric | Medium |
| Biggest risk (Munger) | Structural volume decline (GLP-1 + SNAP + private label + premium) while new capital goes into lower-return acquisitions; estimated 30% probability | Medium |
| Civilization trend (Li Lu) | ★★ — No tailwind; health trends and GLP-1 are headwinds; ritual demand is durable | Medium-high |
| Valuation (Buffett + Duan) | 3-year: **about fair** (base +18.9%; weighted $191.6; ~7.5%/yr with dividends; price ≈ base value $165.9 at a 10% hurdle) / 10-year stress test: **fails at r = 9%, 10%, 11% (expected 2.45% at 10%) — stable, no flip**; passes at ~$100 → position cap downgraded | Medium |

**Valuation release clause**: The 10-year result is not the only judge. It only lowers the position cap. The "Watch" call rests on the combination of (1) no margin of safety on the 3-year view, (2) unresolved volume data, and (3) an unproven $2.8B acquisition by a new team.

### 8.2 Strategy and Price Bands (USD)

| Strategy | Recommendation |
|---|---|
| **No position** | **Watch.** Starter position ≤3% of portfolio at **≤$140** (16.2x FY2026E, 14.8x FY2027E, 4.15% yield, ~16% below the $165.9 base value; 10-year expected IRR 5.0% → cap stays 3%). Raise the cap to 5% at **≤$120** only with evidence (add signals). Normal cap 8% only at **≤$100** (10-year test passes, 10.14%). |
| **Holders** | **Hold; do not add above $140.** Re-test the thesis on Q4 2026 results and 2027 guidance (around February 2027) and on Built's closing (Q1 2027). |
| **Sell signals** | (1) NA Confectionery volume/mix still ≤ −5% in H2 2027, after the 2025–2026 price increases have lapped (structural elasticity); (2) FY2027 adjusted EPS guidance below $9.00 (less than +7% on underlying $8.41); (3) net leverage above 3.0x for more than 24 months, or another >$2B deal before Built is digested; (4) price above $230 (24.4x FY2027E, above the FY2016–FY2020 median adjusted P/E) without EPS upgrades. |
| **Add signals** | (1) NA Confectionery volume/mix ≥ 0 for two quarters in a row; (2) adjusted gross margin ≥ 45% for a full year; (3) U.S. CMG share flat or up year on year for two quarters; (4) Built's first-year results at or above deal guidance; (5) price ≤ $140 with the thesis intact. |

| Price band | Meaning |
|---|---|
| ≤ $100 | 10-year test passes at r = 10%; normal position size allowed |
| ≤ $112.4 | Bear-case value (3-year) |
| ≤ $140 | Buy zone for a starter (~16% margin of safety vs base value) |
| $140 – $200 | Hold zone; $168.76 today; $159.1 weighted value and $165.9 base value today; $191.6 weighted 3-year target |
| $200.7 | Base-case value (3-year) |
| > $230 | Expensive unless earnings beat the base case |
| $265.5 | Bull-case value (3-year) |

### 8.3 Four-Master Commentary (based on verified primary sources)

None of the four masters has published a view on Hershey's stock in the sources checked. Buffett has used the Hershey bar as an example of a good business. Each comment extends a verified quote; it is not the master's view on HSY. Chinese quotes are translated.

**1. Warren Buffett**
- Verified quotes: a customer who finds no Hershey bar will "just go across the street and buy a Hershey bar" (Notre Dame lectures, spring 1991; Tilson transcript, rbcpa.com). See's Candy is "the prototype of a dream business" in an industry where U.S. per-capita consumption is low and does not grow (Berkshire 2007 letter, berkshirehathaway.com/letters/2007ltr.pdf).
- Extension: Hershey passes Buffett's brand test — but 2026 shows the test has a price limit: after +13–14 points of price, about one in ten units did not cross the street. The 2007 letter also shows what makes See's a dream business: it needs little capital and sends its cash to Omaha. Hershey's core is the same kind of business, but management is reinvesting the cash in acquisitions at ~16x EBITDA. Buffett's stated preference is a wonderful business at a fair price. **Stance check**: Buffett's quotes support the business-quality rating; this report's "watch" is a price judgment, not a quality judgment — no conflict. (Berkshire's 13F was not checked for an HSY position.)

**2. Charlie Munger**
- Verified quote: "Invert, always invert." (Harvard School speech, 1986-06-13, quoting Jacobi; jamesclear.com transcript.)
- Extension: Inversion gives Module 4's answer: Hershey fails only if three things happen together — units keep falling, cocoa re-spikes, and new capital earns less than its cost. The first is visible in the Q2–Q3 2026 data and the third is a risk that the incentive design (50% of the bonus on net sales, no ROIC) does not guard against.

**3. Duan Yongping**
- Verified quote (translated): "See's Candies is a good business model": if the shop lacks See's on Valentine's Day and offers a look-alike, you say "I'll check next door" (Xueqiu, 2012-05-02; `reports/段永平/段永平雪球全量原发言.md`, entry 830, xueqiu.com/1247347556/21762871).
- Verified quote (translated): the typical "win while lying down" businesses are Moutai and See's Candy (Xueqiu, 2022-01-04; same file, entry 4102).
- Extension: Duan's "next door" test is the same as Buffett's "across the street" test, and Hershey's bars mostly pass it. But a "lying-down win" needs two things: the brand test **and** no need to reinvest outside the core. Hershey passes the first and is failing the second with its acquisition program. The archive has no Duan comment on Hershey itself (searched for 好时 / Hershey: no match).

**4. Li Lu**
- Verified quote (translated): "The less confident you are in your judgment, the bigger the margin of safety you need." (Peking University Guanghua lecture, 2015-10-23, as compiled in `reports/李录/李录演讲与访谈合集.md`, section 3, which links the original PDF.)
- Extension: confidence in the brand is high, so a small margin of safety would be enough **if** the brand were the only question. Confidence in the volume trend and in Built is low, so this report asks for ~16% below base value for a starter and ~40% below for a full position. No evidence of a Himalaya Capital position in HSY was found (13F not checked); this extends his principle, not his view on Hershey.

### 8.4 AI Analysis Confidence vs Investment Certainty

| Dimension | Level | Explanation |
|---|---|---|
| **AI analysis confidence** | **High for facts, medium for causes** | Financials, guidance, share count, segments, buybacks, governance and valuation maths are verified from SEC filings and a second source. The **cause** of the 2026 volume drop (temporary elasticity vs structural) is not settled by any filing. |
| **Investment certainty** | **Medium (★★★)** | The brand's durability is high-certainty. The 2027–2030 volume path, cocoa prices and Built's returns are not. A rich data set does not reduce these uncertainties. |

Conclusions based on **sufficient data**: price, market cap, balance sheet, 10-year earnings and margins, segment results, price/volume bridge, guidance record, buyback prices, deal history and write-offs, Trust ownership and voting power, compensation design.
Conclusions based on **limited information / inference**: scenario probabilities (20/55/25), the TAM ceiling (share caps and the 0.70 retail-to-manufacturer factor), Built's EBITDA (CEO statement), GLP-1 effect size on Hershey specifically, SNAP impact on Hershey (~0.9% of sales, estimate), total chocolate share (36%, unverified), short interest (conflicting sources).

### 8.5 Limitations

1. **Unmodelled risk (from `terminal_value.py audit` C3)**: a forced sale, a change of control, or a major governance change driven by the Hershey Trust and the Pennsylvania Attorney General. This is not in r, β or the scenarios. It is two-sided: a sale could bring a premium (Mondelez offered $107 in 2016 and reportedly approached again in Dec 2024), but a change of control also returns the U.S. Kit Kat license to Nestlé.
2. Q4 2026 (Halloween sell-through, holiday) is not reported.
3. Built's profit is from a CEO statement (mid-30s% EBITDA margin); audited Built financials are not public.
4. Short interest, analyst targets, Morningstar's rating and some peer multiples are single-source or conflicting.
5. macrotrends.net was not reachable (HTTP 403); StockAnalysis, Yahoo and SEC data replace it.
6. Scenario probabilities are judgments, not data.

### 8.6 Questions That Need First-Hand Checking

1. **Shelf check**: at Walmart, Target, CVS and c-stores, are Hershey bars now promoted (multi-buy, price cuts) as cocoa falls? Promotions would confirm that price is starting to give back.
2. **Private label**: price gap between Hershey's milk chocolate bar and store brands, and shelf space given to each.
3. **GLP-1 households**: do they buy fewer units, smaller packs, or switch to mints/protein bars? (Panel data from Circana / Numerator, if available.)
4. **Halloween 2026**: Hershey's seasonal sell-through vs Mars (Circana seasonal reports, early 2027).
5. **Built**: retailer reorder rates and velocity per store vs Barebells (fastest-growing brand, +173% dollar sales in May 2026, Circana via FoodNavigator).

---

## Appendix: Tool Verification Logs

### A.1 `tools/financial_rigor.py` (exact Decimal arithmetic)

```
verify-market-cap --price 168.76 --shares 200980389 --reported 33.92e9 --currency USD
  Calculated 33.92B USD vs reported 33.92B USD → deviation 0.01% ✅
verify-market-cap --price 168.76 --shares 200980389 --reported 33.91e9 --currency USD
  Calculated 33.92B USD vs reported 33.91B USD → deviation 0.02% ✅

cross-validate (all ✅, ≤ 2.0%):
  Share price 2026-12-18:         StockAnalysis 168.76 | Yahoo 168.76                        (0.00%)
  FY2025 revenue (USD k):         10-K XBRL 11,692,576 | Q4 release 11,692,600 | SA 11,692,600 (0.00%)
  FY2025 net income (USD k):      10-K XBRL 883,259 | StockAnalysis 883,300                  (0.00%)
  TTM revenue (USD k):            calc 12,258,004 | StockAnalysis 12,260,000                  (0.01%)
  TTM net income (USD k):         calc 1,793,601 | StockAnalysis 1,790,000                    (0.10%)
  TTM FCF (USD k):                calc 2,122,285 | StockAnalysis 2,120,000                    (0.05%)
  TTM GAAP EPS:                   releases 8.84 | StockAnalysis 8.84 | Yahoo 8.84             (0.00%)
  Shares outstanding:             10-Q cover 200,980,389 | StockAnalysis 200.98M              (0.00%)
  FY2026 consensus adj. EPS:      Yahoo 8.68 | StockAnalysis 8.68                             (0.00%)
  FY2027 consensus adj. EPS:      Yahoo 9.44 | WallStreetZen 9.58                             (0.74%; Yahoo used)
  Cash 2026-09-27 (USD M):        10-Q 676.7 | Q3 release 676.7                               (0.00%)
  10-year Treasury 2026-12-18:    Treasury CSV 4.98 | Advisor Perspectives 4.98               (0.00%)

verify-valuation --price 168.76 --eps 8.84 --bvps 24.2595 --fcf-per-share 10.5596 --dividend 5.808
  PE 19.09x | earnings yield 5.24% | PB 6.96x | ROE 36.44% | P/FCF 15.98x | FCF yield 6.26% | dividend yield 3.44%
verify-valuation --price 168.76 --eps 8.60  → PE 19.62x
verify-valuation --price 168.76 --eps 8.66  → PE 19.49x
verify-valuation --price 168.76 --eps 9.44  → PE 17.88x

three-scenario --price 168.76 --eps 8.66 --shares 2.00980389 --growth 0.1170 0.0684 -0.0249 --pe 22 19 14 --years 3 --currency USD
  Bull  12%  22x  EPS 12.07  price 265.5  +57.3%
  Base   7%  19x  EPS 10.56  price 200.7  +18.9%
  Bear  -2%  14x  EPS  8.03  price 112.4  -33.4%

calc:
  TTM revenue 11,692,576 + 9,166,983 − 8,601,555 = 12,258,004 | TTM NI 883,259 + 1,473,584 − 563,242 = 1,793,601
  TTM operating profit 1,441,528 + 2,100,987 − 996,615 = 2,545,900 | TTM gross profit 5,141,883 → 41.95%
  TTM OCF 2,565,356 − capex 443,071 = FCF 2,122,285 | BVPS 4,875.7M / 200,980,389 = 24.26 | FCF/share 10.56
  Bear: revenue 12.3 × 0.985³ + 0.6 = 12.35B; × 13.0% = 1.605B; / 0.200B shares = EPS 8.03
  Base: (8.66 − 0.25) × 1.11 = 9.34 → 9.40 × 1.06² = 10.56; revenue 12.3 × 1.03³ + 0.66 = 14.10B; margin 14.75%
  Bull: 9.80 × 1.11² = 12.07; revenue 12.3 × 1.04³ + 0.76 = 14.60B; margin 16.04%
  Growth: bull 11.70%, base 6.84%, bear −2.49%
  Ceiling: 55 × 1.0249⁴ = 60.69B; 60.69×0.35×0.70 + 44.5×1.03⁴×0.05×0.70 + 6×1.10³×0.20×0.70 + 1.3 = 19.04B; 14.60/19.04 = 76.7%
  Weighted 3-year: 0.20×265.5 + 0.55×200.7 + 0.25×112.4 = 191.585
  Value today at 10%: base 200.7/1.1³ + PV(5.81, 6.10, 6.40) = 165.92; weighted = 159.07
  3-year total return: (191.585 + 18.31)/168.76 − 1 = 24.37% → 7.54%/yr
  Reverse DCF: r at g = 3%, ROIC 15%: 0.03 + 0.8/19.49 = 7.11%; 0.03 + 0.8/17.88 = 7.47%; g at r = 10%: 7.40%
  Implied ROIIC: adj. EPS CAGR FY2016–FY2024 ex-tax-cut ((9.37/1.194)/4.41)^(1/8) − 1 = 7.47% → / ~0.50 retention ≈ 14.6–14.9%
  Leverage: net debt 4,449.7 / EBITDA 3,083.8 = 1.44x; pro forma 7,250 / 3,083.8 = 2.35x (2.22x incl. ~$175M Built EBITDA, estimate)
  Built: 2,800 / (500 × 0.35) = 16.0x EBITDA; 2,300 / 175 = 13.1x net of tax benefits (estimate)
  Cumulative NA Confectionery realized price: 1.081 × 1.09 × 1.04 × 1.06 = 1.299; × 1.13 = 1.468 (estimate)
  SNAP: 300 × 0.36 = ~108M → 0.88% of TTM sales (estimate)
```

### A.2 `tools/terminal_value.py`

```
audit --currency USD --r 0.10 --roic 0.15 --g 0.015,0.025,0.035 --rf 0.0498 --beta 1.0
      --discrete-risks "cocoa-price-respike:情景,glp1-volume-erosion:情景,snap-candy-restrictions:情景,
                        built-brands-impairment:情景,cocoa-tariffs:情景,west-africa-multi-year-crop-failure:尾部档,
                        heavy-metal-litigation-recall:尾部档,trust-forced-sale-or-governance-change:未建模"
  C1 currency ✓ (r range 9.0–11.5%, g cap 4.0%; tool's built-in USD reference Treasury 4.70%)
  C2 r−g: 8.5 / 7.5 / 6.5 pp ✓   exit PE 10.6x / 11.1x / 11.8x
  C3 ✓ (warning: trust-forced-sale-or-governance-change not modelled → written in Limitations)
  【准出】 exit code 0

pe --roic 0.15 --g 0.015/0.025/0.035 --r 0.10 → 0.9000/0.0850 = 10.6x | 0.8333/0.0750 = 11.1x | 0.7667/0.0650 = 11.8x

irr (per-share, 10 years, payout = dividend yield):
  at $168.76 (k 0.0344): bear --profit 8.91 --pe 10.6 → −2.20% | base 14.86 / 11.1 → +3.21% | bull 18.76 / 11.8 → +6.19%
  at $150 (k 0.0387): −0.65% | +4.82% | +7.84%  → expected 4.06%
  at $140 (k 0.0415): +0.29% | +5.80% | +8.84%  → expected 5.03%
  at $120 (k 0.0484): +2.47% | +8.07% | +11.15% → expected 7.29%
  at $100 (k 0.0581): +5.24% | +10.94% | +14.08% → expected 10.14% (pass)

flip --name Hershey --r 0.10 --roic 0.15 --g 0.015,0.025,0.035 --p 0.25,0.55,0.20 --irr10=-2.20,3.21,6.19 --k 0.0344 --rf 0.0498
  Δ±2pp: 8% +5.59% (outside range) | 10% +2.45% FAIL | 12% +0.13% (outside range) → 【稳定】 always fails
  Δ±1pp: 9% +3.89% FAIL | 10% +2.45% FAIL | 11% +1.22% FAIL → 【稳定】 always fails
```

### A.3 Publication Audit

- `tools/report_audit.py`: 228 data points extracted, 30 sampled (15%). **30/30 pass → 【准出】.** 16 points were checked against two sources (SEC filings, company releases, StockAnalysis, trade press, own calculation from SEC XBRL). 9 data points have one source: TTM operating margin (SEC XBRL calc; StockAnalysis uses a different operating-income definition), FY2022 price realization (company release), Tanner's Wendy's start date (8-K), LesserEvil cash price (10-K), P/E on FY2023 adjusted EPS (calc), 5-year P/E minimum, Nestlé EV/EBITDA, PepsiCo forward P/E and General Mills dividend yield (StockAnalysis; Yahoo Finance was rate-limited). The other 5 are model assumptions or tool outputs (bull probability, bull 3-year change, bear exit P/E, bear g, bear FY2036 EPS), checked against the tool logs.
- `tools/terminal_value.py audit` re-run on the final parameters (r 10%, ROIC 15%, g 1.5/2.5/3.5%, β 1.0, same risk list): **【准出】**, exit code 0, one C3 warning (Trust forced sale / governance change not modelled — in Limitations).

### A.4 Sources

- SEC EDGAR, CIK 0000047111: FY2025 10-K (hsy-20251231); FY2026 Q3 10-Q (hsy-20260927); Q1–Q3 2026 and Q4 2016–Q4 2025 earnings releases (exhibit 99.1); 2026 proxy (hsy-20260325) and 2025 proxy; Investor Day 2026-03-31 slides (exhibit 99.2); Built Brands 8-K and release (2026-12-03); CEO/CFO/officer 8-Ks (2025-01-09, 2025-07-06, 2026-04-14, 2026-05-28, 2026-09-02, 2026-12-09); older 10-Ks FY2014–FY2024; Forms 4 (Hershey Trust, Tanner, Buck, Voskuil); XBRL company facts.
- StockAnalysis.com (statistics, financials, ratios, forecast, Q3 2026 prepared remarks; peers MDLZ, GIS, PEP, HRL, SJM, CPB, NESN, LISP); Yahoo Finance (HSY quote, key statistics, analysis; CC=F); companiesmarketcap.com; WallStreetZen (FY2027 EPS).
- U.S. Treasury daily par yield curve CSV (2026-12-18); Advisor Perspectives Treasury snapshot (2026-12-18); Trading Economics (cocoa).
- Industry: [NCA State of Treating 2026](https://candyusa.com/2026bitesized); [Snack & Bakery chocolate SOI, Sept 2025](https://digitaledition.snackandbakery.com/september-2025/soi-chocolate/); [FoodNavigator — luxury chocolate grows (NielsenIQ)](https://www.foodnavigator.com/Article/2026/04/29/luxury-chocolate-grows-despite-inflation-and-glp-1-impact/); [Food Dive — Dot's and salty snacks](https://www.fooddive.com/news/hersheys-dots-brand-targets-snacks-growth-beyond-pretzels/831292/); [Grand View — chocolate market](https://www.grandviewresearch.com/industry-analysis/chocolate-market); [Hershey — Halloween share](https://www.thehersheycompany.com/en_us/home/newsroom/blog/hersheyween-returns-how-hershey-defines-the-halloween-season.html).
- Risks: [Cornell — GLP-1 and food purchases](https://www.news.cornell.edu/stories/2025/12/ozempic-changing-foods-americans-buy); [Food Dive — SNAP restrictions](https://www.fooddive.com/news/snap-restrictions-candy-soda-hershey-keurig-drpepper-earnings/813215/); [FoodNavigator — SNAP cost estimate (Numerator)](https://www.foodnavigator.com/Article/2026/06/03/snap-restrictions-could-cost-grocery-and-c-stores/); [NCA SNAP statement](https://candyusa.com/news/nca-statement-on-signed-waivers-to-ban-chocolate-and-candy-from-snap/); [FoodNavigator — cocoa removed from tariffs](https://www.foodnavigator.com/Article/2025/11/14/trump-removes-coffee-beef-cocoa-from-tariff-list/); [DLA Piper — IEEPA ruling](https://www.dlapiper.com/en-za/insights/publications/2026/02/us-supreme-court-holds-ieepa-does-not-authorize-tariffs); [Africa24 — Côte d'Ivoire farmgate price](https://africa24tv.com/cote-divoire-cocoa-cfaf-1200-kg-for-the-2026-2027-season/); [Bloomberg Law — heavy metals case](https://news.bloomberglaw.com/litigation/hershey-sheds-bulk-of-lawsuit-over-heavy-metals-in-chocolate).
- Deals and governance: [ConfectioneryNews — Built takeaways](https://www.confectionerynews.com/Article/2026/12/03/takeaways-from-hersheys-acquisition-of-protein-bar-maker-built-for-28b/); [Finimize — Built](https://finimize.com/content/hershey-pays-28-billion-for-builts-protein-bars); [Just Food — protein bar track record](https://www.just-food.com/newsletters/hersheys-protein-bar-track-record-overshadows-hefty-built-brands-deal); [CNBC — Mondelez $23B bid rejected (2016)](https://www.cnbc.com/2016/07/01/hershey-rejects-23-billion-mondelez-takeover-offer.html); [Bloomberg — Trust rejects Mondelez (2024)](https://www.bloomberg.com/news/articles/2024-12-11/hershey-s-main-owner-said-to-reject-mondelez-s-offer-as-too-low); [Fortune — Trust board overhaul (2016)](https://fortune.com/2016/08/10/hershey-trust-overhaul-board/); [CIO — 1999 ERP failure](https://www.cio.com/article/270245/supply-chain-management-supply-chain-hershey-s-bittersweet-lesson.html).
- Analogues and opinion: [Fortune — Kraft Heinz write-down](https://fortune.com/2019/02/22/kraft-heinz-writedown-stock-buffett/); [AJMC — Philadelphia beverage tax](https://www.ajmc.com/newsroom/sales-of-sweetened-drinks-fell-38-after-philadelphia-beverage-tax); Altria FY2025 10-K; [247wallst — HSY and Built](https://247wallst.com/investing/2026/12/04/hershey-stock-is-26-off-its-high-can-a-2-8-billion-protein-bar-deal-help/); [Stocktwits — Jefferies view](https://stocktwits.com/news-articles/markets/equity/hershey-protein-snack-bet-is-both-offensive-and-defensive-jefferies-says/cN55UHfR9Aj); [Morningstar — HSY wide moat (snippet)](https://www.morningstar.com/stocks/wide-moat-dividend-stock-buy-thats-18-undervalued).
- Masters: Buffett, Notre Dame lectures, spring 1991 ([Tilson transcript, rbcpa.com](https://www.rbcpa.com/wp-content/uploads/2016/12/BuffettNotreDamebyWhitneyTilson.pdf)); [Berkshire Hathaway 2007 letter](https://www.berkshirehathaway.com/letters/2007ltr.pdf); Munger, Harvard School speech, 1986-06-13 ([jamesclear.com transcript](https://jamesclear.com/great-speeches/how-to-guarantee-a-life-of-misery-by-charlie-munger)); `reports/段永平/段永平雪球全量原发言.md` (entries 830, 2894, 4102); `reports/李录/李录演讲与访谈合集.md` (sections 2 and 3).

*This report is for study and research only and is not investment advice.*
