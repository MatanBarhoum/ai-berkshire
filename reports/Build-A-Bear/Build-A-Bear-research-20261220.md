# Build-A-Bear Workshop (NYSE: BBW) — Four-Master Investment Research Report

**Framework**: Warren Buffett · Charlie Munger · Duan Yongping · Li Lu
**Report date**: December 20, 2026
**Data cut-off**: Share price at the December 18, 2026 close ($19.99). Latest filings: FY2025 Form 10-K (fiscal year ended 2026-01-31, filed 2026-04-16), FY2026 Q3 Form 10-Q (quarter ended 2026-10-31, filed 2026-12-10), Q3 earnings release (8-K, 2026-12-03), Form 4 filed 2026-12-09. **FY2026 Q4 (the holiday quarter) is not reported yet**; the company normally reports it in March.
**Currency**: USD for all figures (native SEC reporting currency). No currency conversion in this report.
**Fiscal year**: BBW's fiscal year ends in late January / early February. "FY2025" = 52 weeks ended 2026-01-31. "FY2026" = year ending 2027-01-30.
**Companion report**: `reports/Build-A-Bear/Build-A-Bear-quality-screen-en-20261220.md` (7-metric quality screen: exempt pass, disputed).
**Disclaimer**: For study and research only. Not investment advice.

---

## Summary in Five Lines

1. **Price collapse**: BBW is $19.99, down 63.2% in 12 months (from $54.25) and down from a 52-week high of $72.19. Market cap is $239.5M.
2. **Cause (fact)**: FY2026 guidance was cut three times (revenue midpoint from ~mid-single-digit growth to $482.5M, −9% YoY). Q4 guidance implies revenue −11% to −21% and pre-tax income −40% to −77% YoY.
3. **Valuation (fact + estimate)**: 5.5x TTM GAAP EPS, 7.8x FY2026E consensus EPS, 4.6% dividend yield, no borrowings. But the price is **10.9x the 10-year average EPS** ($1.84 on today's share count). The market is pricing a return toward the decade average, not the FY2021–FY2025 peak.
4. **Core question (uncertain)**: Is FY2021–FY2025 (12–14% pre-tax margin) the new normal, or a cyclical/fad peak above a long-term norm of 0–4%? The data cannot settle this yet.
5. **Decision**: **Watch at $19.99.** A small starter position (≤2% of portfolio) is reasonable at **≤$16**. Position cap 3% (downgraded: the 10-year stress test fails at r = 10% and flips at r = 9%).

---

## Pre-Step: AI Research Bias Self-Awareness

### 1. Information Richness Rating: **Grade B (Moderate)**

| Item | Assessment |
|---|---|
| Rating | **Grade B** |
| Why not A | Listed since 2004 with 20+ years of SEC filings (A-level for financial statements). But sell-side coverage is thin (3–4 analysts per StockAnalysis/S&P), the company no longer gives a comparable-store-sales figure, the "~40% of sales from teens and adults" figure rests on a 2022 LEK consumer survey, and there is no public data on market share in plush or traffic per store. |
| AI research trap | The key question (why FY2026 demand fell) has three competing causes: macro consumer pressure, company execution (e-commerce, product, marketing), and a post-movie / kidult fad fade. An AI can easily write a confident story for any one of them. |
| Counter-strategy | Each causal claim is labelled **Fact** (filed data), **Management claim**, or **Hypothesis**. Valuation uses absolute earnings anchors (decade average, FY2016–FY2019 margins), not the recent peak. |

### 2. AI Research Limitations Statement

- **Sources**: SEC EDGAR (10-K, 10-Q, 8-K, DEF 14A, Form 4, XBRL company facts), Yahoo Finance (price), StockAnalysis.com (second source, S&P Global data), Circana via trade press (industry size), Berkshire Hathaway letters, the repository's Duan Yongping and Li Lu archives. No channel checks, store visits, or consumer surveys.
- **Timing gap**: Q4 FY2026 (about 30% of annual revenue and the largest profit quarter) is not reported. Buybacks after 2026-12-01 are not disclosed.
- **Single-source items**: short interest (25.5% of shares), analyst targets, peer multiples, and the Q3 call commentary come from one source each and are marked.
- **Unmodeled tail risk**: a full cut-off of Asian supply (China 51% + Vietnam 44% of FY2025 merchandise) is not in the valuation. See "Limitations".

### 3. Bias Self-Check

- [x] **Certainty from business or from data volume?** The filings are rich, so it is easy to feel certain about the past. They say little about 2027 demand. Certainty about the business is **low-to-medium**.
- [x] **Halve the data — does the conclusion change?** With only the 10-year income statement, the conclusion is the same: earnings are volatile, the last 5 years are the outlier, and the price is cheap only against those 5 years.
- [x] **Same as consensus?** Partly. The market (25% short interest, −63% price) is bearish; the 3–4 sell-side analysts still say "Buy" with $30–37 targets. This report sits between them: cheap, but not cheap enough for the uncertainty.
- [x] **Is a good business with thin data being under-rated?** Checked in Module 3: the brand and the format have no scaled copy after 29 years. That is a real asset, and the bull case in Module 7 gives it credit.

---

## Module 1: Data Collection and Cross-Validation

All key data passed `tools/financial_rigor.py` cross-validation (deviation ≤ 1.7%; the only gap above 0.1% is explained). Logs are in the Appendix.

### 1.1 Market Snapshot (as of 2026-12-18 close)

| Item | Value | Source / note |
|---|---:|---|
| Share price | $19.99 | Yahoo Finance; StockAnalysis (same) |
| 52-week range | $16.91 – $72.19 | Yahoo Finance |
| 12-month change | −63.2% (from $54.25 on 2025-12-19) | Yahoo Finance, calculated |
| Shares outstanding | 11,982,234 | 10-Q cover, as of 2026-12-09 |
| Market cap (calculated) | **$239.5M** | $19.99 × 11,982,234 |
| Market cap (StockAnalysis) | $235.5M | Uses 11.78M shares = 11,982,234 − 200,201 unvested restricted shares (77,013 time-based + 123,188 performance-based, 10-Q Note 9). Recomputed: 0.00% gap. |
| Cash (2026-10-31) | $9.7M | 10-Q; seasonal low before the holiday quarter |
| Borrowings | $0 | $40M revolver (PNC), undrawn, matures 2030-12-31 |
| Operating lease liabilities | $129.4M | 6.8% weighted discount rate, 6.1 years remaining |
| EV (ex-leases) | $229.8M | Market cap − cash |
| EV (incl. leases) | $359.3M | StockAnalysis: $355.7M |
| Short interest | 3.00M shares, **25.5% of shares out** | StockAnalysis (single source) |
| Analyst targets | $30–$37; S&P average $31.67 (3 targets) | StockAnalysis (single source) |

### 1.2 Ten-Year Income History (USD M)

| Fiscal year | Revenue | Pre-tax income | Pre-tax margin | Net income | Diluted EPS |
|---|---:|---:|---:|---:|---:|
| FY2016 | 364.2 | 5.31 | 1.46% | 1.38 | 0.09 |
| FY2017 | 357.9 | 13.81 | 3.86% | 7.92 | 0.50 |
| FY2018 | 336.6 | −18.51 | −5.50% | −17.93 | −1.23 |
| FY2019 | 338.5 | 1.56 | 0.46% | 0.26 | 0.02 |
| FY2020 | 255.3 | −20.19 | −7.91% | −22.98 | −1.54 |
| FY2021 | 411.5 | 50.71 | 12.32% | 47.27 | 2.93 |
| FY2022 | 467.9 | 61.92 | 13.23% | 47.99 | 3.15 |
| FY2023 (53 wks) | 486.1 | 66.33 | 13.64% | 52.81 | 3.65 |
| FY2024 | 496.4 | 67.14 | 13.53% | 51.79 | 3.80 |
| FY2025 | 529.8 | 67.23 | 12.69% | 52.20 | 3.99 |
| TTM to 2026-10-31 | 507.6 | — | — | 46.2 | 3.66 |
| FY2026E (guidance midpoint) | 482.5 | 49.0 GAAP / 42.0 adjusted | 8.7% adjusted | — | 2.56 (consensus, adjusted) |

Sources: SEC XBRL company facts; FY2025 10-K; StockAnalysis (FY2021–FY2025 match exactly). FY2016–FY2017 years end late December; the 5-week 2018 transition period is excluded.

- **10-year average net income: $22.1M = $1.84 per current share.** The 5-year average (FY2021–FY2025) is $50.4M.
- **Long-run revenue had no growth before 2020**: FY2009 $395.9M → FY2019 $338.5M (−1.6%/yr). FY2019 → FY2025: +7.8%/yr.
- FY2021 net income ($47.3M) was close to pre-tax income ($50.7M) because of a low tax charge in that year; from FY2022 the tax rate is normal (~22–25%).

### 1.3 Cash Flow and Capital Returns (USD M)

| Fiscal year | Operating cash flow | Capex | FCF | Buybacks | Dividends |
|---|---:|---:|---:|---:|---:|
| FY2021 | 28.1 | 8.1 | 19.9 | 4.4 | 19.9 (special) |
| FY2022 | 47.3 | 13.6 | 33.6 | 24.2 | 0.3 |
| FY2023 | 64.3 | 18.3 | 46.0 | 20.5 | 22.1 (incl. special) |
| FY2024 | 47.1 | 19.3 | 27.8 | 31.3 | 11.0 |
| FY2025 | 65.1 | 25.5 | 39.5 | 27.7 | 11.5 |
| TTM to 2026-10-31 | 61.5 | 33.5 | 28.0 | — | — |
| FY2026 9 months | 36.7 | 20.8 | 15.8 | 23.4 | 8.6 |

Sources: SEC XBRL; 10-Q Q3 FY2026; StockAnalysis (TTM FCF $27.956M, matches). Buybacks = the 10-K line "Purchases of Company's common stock". StockAnalysis also adds shares bought for employee tax withholding (FY2025 $1.36M, FY2024 $1.87M), so it shows $29.1M and $33.1M; on the same basis the two sources match exactly.

- FY2021–FY2025: buybacks $108.0M + dividends $64.8M = $172.9M, 69% of net income.
- Buyback prices (calculated from releases): FY2025 average **$54.03** (508,945 shares); FY2026 9 months **$37.83** (618,627 shares); 2026-11-01 to 12-01 **$28.31** (102,430 shares). Since FY2025 the company spent $53.8M on 1,230,002 shares (average $43.74). At $19.99 those shares are worth $24.6M.

### 1.4 FY2026 Quarter by Quarter and the Guidance Path

| Quarter | Revenue | YoY | Net retail sales YoY | E-commerce demand YoY | Pre-tax income (prior year) | Note |
|---|---:|---:|---:|---:|---|---|
| Q1 (to 2026-05-02) | $125.3M | −2.4% | −5.1% | −26.1% | $23.9M ($19.6M); adjusted $16.9M | +$7M IEEPA tariff refund |
| Q2 (to 2026-08-01) | $115.3M | −7.2% | −7.1% | −15.6% | $11.6M ($15.3M) | Chief Growth Officer terminated 2026-08-26 |
| Q3 (to 2026-10-31) | $112.5M | −8.3% | −6.8% | −12.1% | $4.6M ($10.7M) | Commercial + franchise −24.1% |
| Q4 implied by guidance | $121.9–136.9M | **−11.4% to −21.1%** | — | — | $4.9–12.9M ($21.5M): **−40% to −77%** | "Weaker fourth-quarter trends" (CEO) |

| Guidance date | FY2026 revenue | FY2026 pre-tax (adjusted, ex $7M prior-year tariff refund) |
|---|---|---|
| 2026-03-12 (initial) | +mid-single-digit growth (~$550–560M, estimate) | −mid-single-digit to +low-single-digit vs $67.2M |
| 2026-05-28 (cut 1) | $530–550M | $65–71M |
| 2026-08-27 (cut 2) | $500–525M | $60–68M GAAP |
| 2026-12-03 (cut 3) | **$475–490M** | **$38–46M** (GAAP $45–53M) |

Adjusted pre-tax midpoint $42M is **−37.5%** vs FY2025. Adjusted pre-tax margin 8.7% vs 12.7%.

### 1.5 Segments (FY2025, USD M)

| Segment | Revenue | Share | Gross margin | Contribution margin | Contribution share |
|---|---:|---:|---:|---:|---:|
| Direct-to-consumer (stores + e-commerce) | 486.0 | 91.7% | 56.1% | 126.0 (25.9%) | 85.2% |
| Commercial (wholesale, partner-operated units, out-licensing, entertainment) | 38.8 | 7.3% | 55.6% | 20.6 (53.1%) | 13.9% |
| International franchising | 5.1 | 1.0% | 26.4% | 1.4 | 0.9% |
| Unallocated overhead | — | — | — | −81.5 (15.4% of revenue) | — |
| Pre-tax income | 529.8 | | | 67.2 (12.7%) | |

- Q3 FY2026 DTC contribution margin fell to **17.5%** (prior year 21.7%); 9-month 24.1% (prior year 26.0%). This is fixed-cost deleverage: revenue −8.3%, pre-tax income −57.5%.
- Locations at 2026-10-31: **683** = 380 corporately-managed (337 North America, 43 Europe) + 180 partner-operated + 123 franchise. Net new units: FY2025 +64; FY2026 9 months +21 vs guidance "at least 50".
- Sourcing (FY2025 10-K): 75% of merchandise from five vendors; China 51%, Vietnam 44%.

---

## Module 2: Business Essence — Duan Yongping ("The Right Business")

### 2.1 One-Sentence Definition

**BBW sells a 20-minute ritual — choose, stuff, give a heart, name — wrapped around a low-cost plush toy, in rented mall boxes, mostly for birthdays and gifts.** The product is not the bear; it is the experience and the memory. That is why gross margin is ~55% while the bear itself is a commodity.

### 2.2 Business Model Canvas

| Item | BBW |
|---|---|
| Customer | Children (core, birthday trips ~1/3 of business per 10-K); teens and adults ~40% of sales (company deck citing 2022 LEK survey) |
| Why they pay | Personalisation, a social occasion, licensed characters (Sanrio, Disney, Pokémon, Nintendo, etc.) |
| Purchase type | One-off, occasion-driven (birthday, holiday, gift). No subscription. Loyalty programme exists but there is no lock-in. |
| Channel | Vertical retail (380 company stores), e-commerce, capital-light partner-operated units (Carnival, Great Wolf Lodge), franchise (123), wholesale |
| Cost structure | Merchandise from Asia + rent + store labour. Rent and occupancy are inside cost of merchandise sold, so gross margin is not comparable with toy makers. |
| Capital intensity | Low: FY2025 capex $25.5M (4.8% of revenue) |

### 2.3 Profitability vs Peers (latest fiscal year or TTM)

| Company | Model | Gross margin | Comment |
|---|---|---:|---|
| BBW | Experiential retail | 55.8% (FY2025, includes occupancy) | Margin comes from the experience, not the toy |
| Mattel / Hasbro / JAKKS | Toy makers, wholesale | Not compared | Different cost basis (no store rent in COGS); data not collected for this report |
| Pop Mart (HKEX: 9992) | IP collectibles, own stores + machines | Not compared | Data not collected; listed as competitor in BBW 10-K |

Gross-margin peer data: **data insufficient** in this report. The defensible statement is narrower: BBW's own gross margin moved from 38–47% (FY2016–FY2020) to 53–56% (FY2021–FY2025), and Q3 FY2026 fell to 52.8% (−90 bp YoY) on occupancy deleverage.

### 2.4 Operating Leverage (Fact)

- Upside: FY2020 → FY2021 revenue +61%, pre-tax from −$20.2M to +$50.7M.
- Downside: Q3 FY2026 revenue −8.3% → pre-tax −57.5%. Q4 guidance: revenue −11% to −21% → pre-tax −40% to −77%.
- Fixed costs: lease cash payments ~$44.6M/yr (9-month $33.4M, annualised estimate), store labour, overhead $81.5M.

### 2.5 Duan-Style Questions

**What is good about this business?** No scaled competitor has copied the "make-your-own" format in 29 years. Unit economics are strong in good years (25.9% DTC contribution margin, low capex). The capital-light partner-operated and franchise units extend the brand at low cost.

**What is not good?** Demand is occasional and partly fashion-driven. Fixed costs are high. The only lasting asset is the brand, and the brand's sales depend on licensed characters owned by others.

**If one sentence describes it**: "A good format inside a hard industry (mall retail)." That is not the kind of business Duan describes as "easy to hold for ten years".

---

## Module 3: Moat Assessment — Warren Buffett

### 3.1 Five Moat Tests

| Moat | Evidence | Rating |
|---|---|---|
| Brand / pricing power | High awareness, 29-year multi-generational brand. Selective price increases FY2024–FY2025 held volume. **But** in FY2026 promotions increased (Q2 gross margin −340 bp on "occupancy deleverage and increased promotional activity") and traffic fell. Pricing power is conditional on demand. | ★★★ |
| Switching costs | None. A birthday trip or a gift can go anywhere. | ★ |
| Network effects | None for the core. Weak social-media effects (kidult content, collector culture). | ★ |
| Scale | Small: $530M revenue. Some sourcing and licensing scale vs. local "make-your-own" shops; tiny vs. Mattel, Hasbro, Jazwares, Pop Mart. | ★★ |
| Technology / IP | No patents of importance. Own IP is limited; licensed IP belongs to Disney, Sanrio, Pokémon, etc. The 10-K itself says the market has "low barriers to entry". | ★ |

**Overall: narrow moat (★★).** The moat is brand plus format know-how, not structure.

### 3.2 Moat Trend

- **FY2016–FY2025 (widened)**: Store base restructured (weak mall stores closed in 2020, Discovery format = 54% of stores), new channels (partner-operated, franchise, wholesale), kidult demand. Pre-tax margin moved from ~0–4% to ~13%.
- **FY2026 (signs of narrowing, uncertain)**: E-commerce demand −12% to −26% each quarter. Management blamed "lower digital search visibility and site experience" on the Q3 call (Webull transcript summary, single source). Commercial revenue guidance moved from "+20% or more" to "−10% to −15%". Licensed-product demand is lower against FY2025's movie-driven base (management commentary as summarised by StockAnalysis and the companion quality-screen report; not re-read in the transcript).
- **Hypothesis (not verified)**: teen/adult collector spending moved part of its wallet to blind-box IP collectibles (e.g., Pop Mart), which BBW's 10-K lists as a competitor. No BBW data confirms or denies this.

### 3.3 Buffett-Style Questions

**Will the moat exist in 10 years?** The format probably survives (it survived 2008–2019 with flat revenue and repeated losses). The **profit level** of FY2021–FY2025 is much less certain.

**What could destroy it?** (1) Fewer mall visits plus fixed rents; (2) loss of key licences; (3) the brand becomes "for little kids only" again as the kidult wave fades; (4) a scaled competitor builds a better experience.

---

## Module 4: Inversion and Risk List — Charlie Munger ("Invert, Always Invert")

### 4.1 Paths to Failure

| # | Path | Probability (estimate) | Impact | Evidence / trigger |
|---|---|---|---|---|
| 1 | Margin reverts to FY2016–FY2019 level (0–4% pre-tax) as traffic falls and fixed costs stay | 25–30% | High: EPS → ~$0.5–1.4 | Q3 pre-tax margin already 4.1%; Q4 guidance implies 4–9% |
| 2 | Kidult / licensed-IP demand fades (high movie-driven FY2025 base, collector shift) | 30–40% (partly overlaps #1) | Medium-high | Licensed demand lower; commercial guide −10% to −15% |
| 3 | Capital allocation error: buybacks at high prices, cash too low | Already happened in part | Medium | $53.8M at $43.74 avg since FY2025; cash $9.7M |
| 4 | Tariff shock (Section 122/301 or new rates on China/Vietnam) | 20–30% | Medium: FY2025 ~$11M, FY2026 $10–11M ongoing | 12.5% current rate; IEEPA refund was one-off |
| 5 | Loss of a key licensor (Disney, Sanrio, Pokémon, Nintendo) | 10% | Medium | Licences are for limited terms (10-K) |
| 6 | New CEO's strategy fails (fast unit growth, Orlando flagship, wholesale) | 20–30% | Medium | Three guidance cuts in his first 6 months; CGO terminated |
| 7 | Unionisation raises store labour cost | 10–20% | Low-medium | One store voted to unionise in Dec 2025 (10-K) |
| 8 | Securities class action (filed 2026-11-17) | Settlement likely within insurance (estimate) | Low | 10-Q Note 12; company "cannot reasonably estimate" loss |
| 9 | Asian supply cut-off (China 51% + Vietnam 44%) | Low | Very high | **Not modelled** — see Limitations |

### 4.2 Historical Analogies (qualitative)

| Analogy | What happened | Lesson for BBW |
|---|---|---|
| BBW itself, FY2009–FY2019 | Revenue flat at $337–401M for 11 years; 4 losses in FY2009–FY2013, 2 more in FY2018/FY2020 | The base rate for this company is low margins. FY2021–FY2025 is the exception so far. |
| Collectible fads (Beanie Babies late 1990s; Squishmallows boom 2021–2023) | Fast rise driven by collectors, then normalisation | Collector demand is real but unstable |
| Crocs 2007–2008 → reinvention after 2017 | Fad collapse, then a second life with better management | A fad brand can come back, but the gap can be 5–10 years |
| Mall specialty retail broadly | Long decline in traffic since 2010s | Fixed rent + falling traffic = margin squeeze |

### 4.3 Multidisciplinary Check and Biases

- **Operating leverage (physics of fixed cost)**: The same structure that gave +$71M pre-tax swing in FY2021 is now working in reverse.
- **Regression to the mean (statistics)**: 5 good years after 11 poor ones. The prior favours partial mean reversion, not full persistence.
- **Narrative bias**: "Kidults are a permanent new market" and "BBW is a broken mall fad" are both stories. The data supports neither fully.
- **Anchoring**: Investors anchored on $72 (52-week high) see "cheap"; investors anchored on $2–5 (2019–2020) see "expensive". This report anchors on earnings power.
- **Incentive bias (Munger)**: Executive performance shares vest on cumulative **revenue** and EBITDA (2025–2027 proxy). A revenue target rewards store-count growth even when returns on new units fall.

### 4.4 The Bear Case (the strongest form)

1. FY2021–FY2025 was a once-in-a-generation combination (stimulus, mall reopening, TikTok kidult wave, *Stitch*). It is reversing.
2. E-commerce, the "largest store" and the teen/adult channel, has fallen every quarter of FY2026.
3. Management bought back stock at $54 and $38, let cash fall to $9.7M, and missed guidance three times.
4. The 25.5% short interest (single source) shows many professional investors expect more downside.

### 4.5 Munger-Style Questions

**Where am I most likely wrong?** In the bear direction: if Q4 shows DTC stabilising and FY2027 pre-tax margin returns to 10%+, this report is too cautious at $20. In the bull direction: if FY2027 revenue falls below $450M, the bear case ($8) becomes the base case.

**Why would smart people not buy?** Because "cheap on peak earnings" is the most common value trap in retail. Buffett named the pattern (see Module 8.3).

---

## Module 5: Management — Duan ("The Right People") + Buffett (Integrity)

### 5.1 People

| Person | Role | Fact |
|---|---|---|
| Sharon Price John | CEO 2013 – 2026-06-11; director to 2027 | Led the turnaround; retired after a "planned succession" (8-K 2026-03-12). Owns ~181,653 shares after an Aug-2026 sale. |
| J. Christopher Hurt (59/60) | CEO since 2026-06-11 | Joined 2015 as COO; led store restructuring and international expansion; from 2024 brand, merchandising, marketing, licensing. Base $700K, target bonus 100%, LTI $1.2M (70% performance-based). |
| Voin Todorovic | CFO + CAO (promoted 2026-06-11) | Base ≥ $500K |
| Craig Leavitt | Non-executive chair | Former Kate Spade CEO |
| Maxine Clark | Founder, director | 87,121 shares |

Ownership: all directors and executive officers **4.0%** (502,388 shares, proxy 2026-04-14). Largest holders: Divisadero Street Capital 10.0%, Pacifica Capital 8.1%, BlackRock 7.7%, Thrivent 7.3%, Vanguard 6.7%, De Lisle Partners 6.1%.

### 5.2 Key Decisions

| Date | Decision | Result | Rating |
|---|---|---|---|
| 2020 | Closed weak mall stores; new Discovery format; shift to tourist / non-mall sites | Basis of FY2021–FY2025 margins | ★★★★★ |
| 2021–2024 | Partner-operated and franchise units (capital-light) | Units +64 in FY2025; commercial contribution margin 53% | ★★★★ |
| 2020→2025 | China sourcing from >90% to 51% (Vietnam 44%) | Reduced tariff exposure | ★★★★ |
| FY2022–FY2024 | Buybacks of $76M at roughly $15–$45 per share (estimate from price range) | Mostly near or above today's price | ★★★ |
| FY2025–FY2026 | Buybacks $53.8M at average $43.74; cash down to $9.7M | Paper loss ~$29M at $19.99 | ★★ |
| 2026 | Three guidance cuts; CGO terminated (Aug); class action (Nov) | Credibility damaged | ★★ |
| 2026-12-08 | CEO open-market purchase: 12,000 shares at $20.28 (~$243K) | Positive alignment signal; ~35% of his $700K base salary | ★★★★ |

**Insider sale before the Q2 miss (fact, with context)**: the former CEO sold 6,818 shares at $40.03 on 2026-08-24, three days before the Q2 release (stock −27.3% on 2026-08-27). The Form 4 states the sale was under a **Rule 10b5-1 plan adopted 2026-03-19**. A pre-set plan reduces, but does not remove, the governance question.

### 5.3 Compensation and Alignment

- FY2025 CEO total pay $3.40M; pay ratio 983:1 (median employee: part-time store associate, $3,454). Say-on-pay 2025: ~87% support.
- Performance shares vest on cumulative EBITDA and revenue (2025–2027). FY2026 performance shares will likely pay little (forfeitures already visible in the 10-Q).
- Insider ownership of 4% is low for a $240M company. Hurt's ~71,000 shares are worth ~$1.4M.

### 5.4 Duan-Style Question

**If the CEO left, could the company keep its competitiveness?** The 2026 test is the reverse: the long-time CEO left and results fell at once. Causality is **uncertain** — the decline started in Q1 under the old CEO, and macro factors are real. But the new team owns the FY2027 outcome. Rating for the new team: **not yet proven (★★)**.

---

## Module 6: Industry and Civilization Trend — Li Lu

### 6.1 Is There a Civilization-Level Shift?

**No.** Plush toys and children's birthday outings are mature, slow-changing categories. BBW is not on a technology curve. Two cultural trends help it, and one hurts:

| Trend | Direction | Evidence |
|---|---|---|
| "Kidults" (teen and adult buyers of toys) | Tailwind | Circana: global toy market 2025 ≈ $123B, +8% (Spielwarenmesse / eMarketer summary of the 2026 Global Toy Report); kidults and collectibles cited as drivers |
| Licensed toys | Tailwind (but borrowed) | Circana: licensed toys +15%, 37% of the global market in 2025 |
| Experience economy | Tailwind | Qualitative |
| Mall traffic / plush category in the U.S. | Headwind | Circana U.S.: plush among the steepest-declining U.S. categories in 2025 |
| Fewer children per household (developed markets) | Headwind | Qualitative; not quantified here |

Note: Circana sources give 2025 global growth as 7% (12 tracked markets, January 2026 release) and 8% ($123B, 2026 report). The plush segment size is in a member-only report: **data insufficient**.

### 6.2 TAM and BBW's Position

- BBW revenue $530M ≈ **0.43%** of the $123B global toy market (calculated). TAM is not the constraint.
- The real constraint is BBW's own footprint: ~380 company stores × ~$1.30M DTC revenue per store (FY2025, incl. e-commerce), plus partner/franchise units that buy at wholesale. **Estimate**: a realistic 3-year revenue ceiling is ~$650M (used in Module 7).
- Value-chain position: BBW is the retailer and brand owner; it does not make the product (five vendors = 75% of purchases) and does not own most of the hit characters (licensors do). It sits between two stronger parties.
- Concentration: supplier concentration high (top 5 = 75%); customer concentration none (consumers).

### 6.3 Li Lu-Style Question

**In 20 years, is BBW "the Standard Oil of its era" or "a 3Com"?** Neither. The most likely result is a durable niche brand with volatile earnings: a "mall-era survivor" that lives on, but whose profits rise and fall with fashion and traffic. It is not a compounding franchise.

---

## Module 7: Valuation and Margin of Safety — Buffett ("Intrinsic Value") + Duan ("The Right Price")

### 7.1 Current Pricing (tool-verified, price $19.99)

| Metric | Value | Basis |
|---|---:|---|
| P/E (TTM, GAAP) | 5.46x | EPS $3.66 (includes $5.3M after-tax one-off tariff refund) |
| P/E (TTM, adjusted) | 6.11x | Adjusted EPS $3.27 |
| P/E (FY2026E) | 7.81x | Consensus adjusted EPS $2.56 (StockAnalysis) |
| P/E (FY2027E) | 6.97x | Consensus EPS $2.87 (StockAnalysis) |
| **P/E on 10-year average EPS** | **10.86x** | $1.84 per current share |
| P/B | 1.57x | BVPS $12.73 |
| P/FCF (TTM) | 8.57x | FCF/share $2.33; FCF yield 11.7% |
| EV/EBITDA (ex-leases) | 3.0x (adjusted 3.3x) | TTM EBITDA $76.7M (adjusted $69.7M) |
| Dividend yield | 4.60% | $0.92 per year |
| FY2025 cash returned / today's market cap | 16.3% | $39.0M |

### 7.2 Reverse DCF: What Is Priced In?

At r = 10%, zero growth and full payout, price = sustainable EPS / r. **$19.99 implies a permanent EPS of ~$2.00**, or net income of **~$24.0M** (pre-tax ~$31.7M, ~6.6% pre-tax margin on FY2026E revenue).

- That is **24.5% below** the FY2026 adjusted pre-tax guidance midpoint ($42M) and **54% below** FY2025 net income.
- It is almost exactly the **10-year average net income ($22.1M)**.
- Interpretation: the market assumes BBW's earnings revert most of the way to the decade average. It is not pricing the FY2026 guidance as the floor.

### 7.3 Three-Scenario Valuation (FY2026E → FY2029E, 3 years)

All parameters are **assumptions for scenario analysis, not data points**.

**Bear — anchored on absolute fundamentals**
- FY2029 revenue $430M (−3.7%/yr: traffic keeps falling, e-commerce weak, commercial does not recover).
- Pre-tax margin 5.0%: between the FY2016–FY2019 average (~0.1%) and the FY2026E adjusted 8.7%. Q3 FY2026 was already 4.1%.
- Pre-tax $21.5M → net income $16.1M (25% tax) → shares 11.5M (buybacks mostly stop) → **EPS $1.40**.
- Exit P/E **6x**: absolute basis = BBW's own lowest fiscal-year-end P/E in the profitable period (5.8x FY2021, 6.0x FY2023, StockAnalysis). Cross-check: 2019-style EV/Sales ~0.2x × $430M ≈ $86M ≈ $7.5/share.

**Base**
- FY2029 revenue $505M (+1.5%/yr: units grow mostly in low-revenue partner/franchise formats; DTC flat).
- Pre-tax margin 9.5% (tariffs ~2 points of margin are permanent; below FY2022–FY2025's 12.7–13.6%).
- Net income $36.2M; shares 11.2M → **EPS $3.23**.
- Exit P/E **9x**: between the 5.8x trough and the 10.8x FY2024 year-end; close to Mattel (8.3x TTM) and JAKKS (9.6x forward).

**Bull**
- FY2029 revenue $560M (+5.1%/yr; above the FY2025 peak); pre-tax margin 12.7% (= FY2025 actual) → net income $53.7M; shares 10.8M → **EPS $4.97**.
- **Ceiling check**: TAM basis — $560M = 46% of a 1% share of global toys ($1.23B): passes. Footprint basis — $560M = **86%** of the ~$650M footprint ceiling estimate (above the 80% limit). **Action: exit P/E compressed from 12x to 11x** (FY2024 year-end 10.8x).

| Scenario | EPS growth/yr | FY2029E EPS | Exit P/E | 3-year price | Change | Probability (estimate) |
|---|---:|---:|---:|---:|---:|---:|
| Bull | +24.7% | $4.97 | 11x | **$54.7** | +173.5% | 20% |
| Base | +8.1% | $3.23 | 9x | **$29.1** | +45.4% | 50% |
| Bear | −18.2% | $1.40 | 6x | **$8.4** | −58.0% | 30% |
| **Probability-weighted** | | | | **$28.0** | +40% | plus ~$2.76 dividends if maintained |

Base-case value today (3-year target discounted at 10% + dividends): about **$24** (estimate). At $19.99 the discount to base value is ~17%.

### 7.4 Historical and Peer Valuation

**BBW's own history (P/E at fiscal-year-end prices, StockAnalysis)**: FY2021 5.8x · FY2022 7.1x · FY2023 6.0x · FY2024 10.8x · FY2025 14.5x. Today 5.5x TTM / 7.8x FY2026E. In FY2019–FY2020, quarterly-sampled month-end closes ranged $2.36–$5.60 (market cap roughly $35–90M) when earnings were near zero.

**Peers (StockAnalysis, 2026-12-18, single source)**:

| Company | Market cap | P/E TTM | P/E forward | Note |
|---|---:|---:|---:|---|
| BBW | $0.240B (10-Q share count; StockAnalysis $0.236B ex-unvested shares) | 5.5x | 7.8x | Experiential retail |
| Mattel (MAT) | $4.00B | 8.3x | 11.0x | Toy maker |
| Hasbro (HAS) | $15.72B | 16.8x | 16.6x | Toys + games IP |
| JAKKS Pacific (JAKK) | $0.38B | 14.8x | 9.6x | Licensed toys |
| Funko (FNKO) | $0.40B | 93.7x | 23.3x | Collectibles (depressed earnings) |
| Pop Mart (9992.HK) | HK$178.6B | 11.9x | 15.5x | IP collectibles; multiples only, no FX conversion |

BBW trades at the lowest P/E in the group. Part of the discount is justified: it is the only mall-based retailer, the smallest, and has the most volatile earnings history.

### 7.5 Ten-Year Discounted Valuation (Position-Size Stress Test)

**Inputs (audit passed: C1 ✓ C2 ✓ C3 ✓, one warning)**

| Input | Value | Reason |
|---|---|---|
| Currency | USD | Same as cash flows |
| r | **10%** | Mid of the USD range 9–11.5%; 10-year Treasury 4.98% (Yahoo ^TNX, 2026-12-18) + ~5% equity premium |
| ROIC (incremental, steady state) | **12%** | Between the implied value from FY2021–FY2025 (~8%: net income grew ~2.5%/yr while 31% was retained) and stock ROIC incl. leases (~14% StockAnalysis; ~20% on FY2025 NOPAT, estimate) |
| g (perpetual after year 10) | **0% / 1.5% / 3%** | USD cap 4%. Mature category, mall headwinds. |
| r − g | 10.0 / 8.5 / 7.0 pp | All ≥ 5 pp |
| Exit P/E = (1 − g/ROIC)/(r − g) | **10.0x / 10.3x / 10.7x** | Formula only, no peer analogy |
| Discrete risks | Mall-traffic collapse, licensor loss, tariff shock → scenarios; class action → tail tier; **Asian supply cut-off → not modelled** | C3 |

**Ten-year IRR (per-share basis; buybacks and stock comp are in the terminal share count; payout = dividend yield)**

| Scenario | FY2036E net income | Shares | EPS | Exit P/E | Payout | 10-year IRR |
|---|---:|---:|---:|---:|---:|---:|
| Bear (30%) | $12M (revenue ~$400M × ~4% net) | 11.5M | $1.04 | 10.0x | 2.3% (dividend halved) | **−4.03%** |
| Base (50%) | $40.2M ($36.2M × 1.015^7) | 9.8M | $4.10 | 10.3x | 4.6% | **+12.37%** |
| Bull (20%) | $66.0M ($53.7M × 1.03^7) | 9.0M | $7.34 | 10.7x | 4.6% | **+19.26%** |
| **Expected** | | | | | | **+8.83%** |

**Discount-rate flip test (`terminal_value.py flip`)**

| r | Expected IRR at $19.99 | Result | Expected IRR at $16 | Result |
|---|---:|---|---:|---|
| 8% (outside range, reference) | +11.70% | Pass | — | — |
| 9% | +10.15% | Pass | +13.52% | Pass |
| **10% (base)** | **+8.83%** | **Fail** | **+12.17%** | **Pass** |
| 11% | +7.67% | Fail | +10.98% | Fail (by 0.02 pp) |
| 12% (outside range, reference) | +6.64% | Fail | — | — |

- **Result at $19.99: the stress test fails at r = 10% and flips to a pass at r = 9%.** Label: **"Sensitive to discount rate — position size downgraded."**
- At $16 the test passes at r = 9% and 10% and is at break-even at 11%.
- The result depends heavily on the 30% bear weight. Bear IRR is −4% because the bear case keeps BBW profitable; a return to losses (as in FY2018/FY2020) would be worse.

### 7.6 Valuation Divergence Reconciliation

| View | Role | Result |
|---|---|---|
| 3-year scenarios | **Pricing judgment** ("is it cheap?") | Yes on the base case (+45%); probability-weighted +40% plus dividends |
| 10-year stress test | **Position-size test**, not a veto | Fails at r = 10% (8.83%), flips at 9% |
| Modules 2–6 | Quality and certainty | Business ★★★, moat ★★, management ★★, trend ★★ |

**How the conclusion is formed**: The 3-year view says the stock is cheap against a base case. The 10-year view says the price does not pay enough for the 30% chance that earnings return to the old norm. The six dimensions say certainty is low: a narrow moat, a new management team that has missed three times, and a business whose 10-year average earnings ($1.84/share) are half of its recent earnings. **The decision ("Watch at $20; small starter at ≤$16; cap 3%") comes from all six dimensions together.** The 10-year test alone only lowers the cap (from 5% to 3%); it does not by itself make the decision "avoid".

**Buffett-style question**: If r is wrong by 2 points, does the conclusion flip? At $19.99, yes (pass at 9%, fail at 10%). At $16, the conclusion holds across 9–10%. So the $16 entry level buys the company, not the discount rate.

---

## Module 8: Decision Memo

### 8.1 Six Dimensions

| Dimension | Conclusion | Confidence |
|---|---|---|
| Business quality (Duan) | ★★★ — Good format and unit economics in good years (55.8% gross margin, 25.9% DTC contribution margin, low capex); occasion-driven demand and high fixed costs | Medium |
| Moat (Buffett) | ★★ — Narrow: brand + format know-how; no switching costs; licensed IP belongs to others; pricing power weakened in 2026 | Medium |
| Management (Duan + Buffett) | ★★ — Strong 2020 turnaround record (old team); new CEO has three guidance cuts, expensive buybacks; positive: CEO bought $243K of stock at $20.28 | Medium-low |
| Biggest risk (Munger) | Fixed-cost deleverage + demand fade returning margins to the FY2016–FY2019 norm (0–4% pre-tax); estimated 25–30% probability | Medium |
| Civilization trend (Li Lu) | ★★ — No paradigm shift; kidult and licensing tailwinds are borrowed; U.S. plush and mall traffic are headwinds | Medium-high |
| Valuation (Buffett + Duan) | 3-year: **cheap on the base case** (+45%; weighted $28.0) / 10-year stress test: **fails at r = 10% (8.83%), flips at r = 9% → sensitive, cap downgraded**; passes at $16 | Medium |

**Valuation release clause**: The 10-year result is not the only judge. It only lowers the position cap. The "Watch" call below rests on the combination of a narrow moat, unproven new management, an unreported Q4 with guidance implying −40% to −77% pre-tax, and a ~17% discount to base value that is too small for this level of uncertainty.

### 8.2 Strategy and Price Bands (USD)

| Strategy | Recommendation |
|---|---|
| **No position** | **Watch.** Starter position ≤2% of portfolio at **≤$16** (6.25x FY2026E EPS, 8.7x 10-year average EPS, 5.75% yield; 10-year test passes at r = 10%). Maximum position **3%**, and only after evidence (see add signals). |
| **Holders** | **Hold; do not add between $16 and $30.** Re-test the thesis on the Q4 FY2026 results (expected ~March 2027). |
| **Sell signals** | (1) FY2027 guidance: revenue < $460M or adjusted pre-tax margin < 6%; (2) revolver drawn to fund buybacks or dividends; (3) a key licensor lost; (4) price > $35 without earnings recovery (≈10.8x base FY2029 EPS, above the base 3-year target). |
| **Add signals** | (1) Two quarters in a row with net retail sales flat or up YoY; (2) e-commerce demand stops falling; (3) commercial revenue back to growth; (4) more open-market insider buying; (5) price ≤ $16 with the thesis intact. |

| Price band | Meaning |
|---|---|
| ≤ $8.4 | Bear-case value (3-year) |
| ≤ $16 | Buy zone (margin of safety ~33% vs ~$24 base value) |
| $16 – $30 | Hold zone; $19.99 today; ~$24 base value today; $29.1 base 3-year target |
| > $35 | Fully valued unless earnings recover |
| $54.7 | Bull-case value (3-year) |

### 8.3 Four-Master Commentary (based on verified primary sources)

None of the four masters has commented on BBW. Each comment below extends a verified primary quote. All quotes are short excerpts; Chinese quotes are translated.

**1. Warren Buffett**
- Verified quotes: "turnarounds seldom turn" (Berkshire 1979 shareholder letter, on the Waumbec Mills purchase — berkshirehathaway.com/letters/1979.html). On retailers: "This shooting-star phenomenon is far more common in retailing" (1995 letter, on R.C. Willey — berkshirehathaway.com/letters/1995.html).
- Fact: Berkshire Hathaway owns Jazwares (Squishmallows), a plush competitor that BBW's 10-K names, through its 2022 acquisition of Alleghany (CNBC, 2023-07-02; Toy Book, 2022-03-23).
- Extension: Buffett's own words describe both halves of BBW's history — a "turnaround" that did turn in 2021, and a retailer whose returns can "nosedive". He would most likely put BBW in the "too hard" pile: the price is low, but he prefers "a good business purchased at a fair price" (same 1979 passage). **Stance check**: this report's "watch / small position at ≤$16" is more permissive than Buffett's stated preference. The conflict is noted, not hidden.

**2. Charlie Munger**
- Verified quote: "Invert, always invert." (Munger quoting Jacobi, Harvard School commencement speech, 1986-06-13; transcript at jamesclear.com/great-speeches/how-to-guarantee-a-life-of-misery-by-charlie-munger).
- Extension: Inverting gives Module 4's answer: BBW fails if traffic falls, rent stays and the fad fades — three conditions that were all partly visible in FY2026 Q3. Munger would also point to the incentive design: executive shares that vest on **revenue** encourage unit growth regardless of return.

**3. Duan Yongping**
- Verified quote (translated): "Products without differentiation can hardly make big money over the long term" (Xueqiu, 2018-11-05; `reports/段永平/段永平雪球全量原发言.md`, entry 1263).
- Verified quote (translated): buyback is "always the best way to use cash (at a reasonable price)" (Xueqiu, 2011-12-02; same file, entry 381).
- Extension: BBW **is** differentiated — nobody else offers the heart ceremony at scale — which is why it can earn 55% gross margins. Duan's second quote cuts the other way: the condition "at a reasonable price" was not met when BBW bought back stock at $54 in FY2025 and then let cash fall to $9.7M. Buybacks at $20 would meet his condition better than those at $54.

**4. Li Lu**
- Verified quote (translated): "The less confident you are in your judgment, the bigger the margin of safety you need." (Peking University Guanghua lecture, October 2015, as compiled in `reports/李录/李录演讲与访谈合集.md`, section 3; the compilation states it follows the original text as closely as possible, with the original PDF linked there.)
- Extension: This is the core of the price bands. Confidence in BBW's 2029 earnings is low, so the required discount is larger: ~33% (≤$16) instead of the ~17% available at $19.99. This report found no evidence of a Li Lu / Himalaya Capital position in BBW (not on the proxy's 5%-holder list; 13F filings not checked). This comment extends his principle; it is not his view on BBW.

### 8.4 AI Analysis Confidence vs Investment Certainty

| Dimension | Level | Explanation |
|---|---|---|
| **AI analysis confidence** | **Medium-high for facts, low for causes** | Financials, guidance, share count, buybacks, insider trades and valuation maths are verified from SEC filings and a second source. The **cause** of the FY2026 decline (macro vs execution vs fad) is not settled by any filing. |
| **Investment certainty** | **Low (★★)** | Data volume does not equal certainty. No filing can say whether 2029 margins look like 2019 (0.5%) or 2024 (13.5%). |

Conclusions based on **sufficient data**: price, market cap, balance sheet, 10-year earnings history, guidance cuts, segment economics, buyback prices, insider trades.
Conclusions based on **limited information / inference**: probability weights (20/50/30), the footprint revenue ceiling (~$650M), the "collector wallet moved to blind boxes" hypothesis, the effect of the CEO change, the class-action outcome.

### 8.5 Limitations

1. **Unmodeled risk (from `terminal_value.py audit` C3)**: a full cut-off of Asian supply (China 51% + Vietnam 44% of FY2025 merchandise) by war, embargo or sanctions. This is not in r, β or the scenarios. It would stop most of the product flow for months.
2. Q4 FY2026 is not reported; Q4 is the largest profit quarter. Guidance implies Q4 pre-tax of $4.9–12.9M.
3. Short interest, analyst targets, peer multiples and Q3 call commentary are single-source.
4. Plush market size and BBW's market share: data insufficient (Circana's report is member-only).
5. Probability weights are judgments, not data.

### 8.6 Questions That Need First-Hand Checking

1. Store traffic vs. ticket: is the DTC decline fewer visits or lower spend per visit? (Store visits on weekends; ask staff about birthday bookings.)
2. Is the e-commerce decline fixed? (Track search ranking and site speed; Q4/Q1 e-commerce demand.)
3. Teen/adult demand: is it moving to blind-box collectibles? (Visit Pop Mart and BBW stores in the same mall.)
4. Partner-operated unit economics: are Carnival, Great Wolf Lodge and other partners re-ordering at the same rate?
5. Does the Orlando ICON Park flagship earn its cost, or is it a brand expense?

---

## Appendix: Tool Verification Logs

### A.1 `tools/financial_rigor.py` (exact Decimal arithmetic)

```
verify-market-cap --price 19.99 --shares 11982234 --reported 235520000 --currency USD
  Calculated 239.52M USD vs reported 235.52M USD → deviation 1.70% ⚠️ (share basis differs)
verify-market-cap --price 19.99 --shares 11782033 --reported 235520000 --currency USD
  Calculated 235.52M USD vs reported 235.52M USD → deviation 0.00% ✅
  (11,782,033 = 11,982,234 − 77,013 − 123,188 unvested restricted shares)

cross-validate (all ✅, ≤ 2.0%):
  FY2025 revenue (USD k):      10-K 529,832 | Q4 release 529,800 | StockAnalysis 529,832   (max 0.01%)
  FY2025 net income (USD k):   10-K 52,203  | StockAnalysis 52,203                         (0.00%)
  TTM revenue (USD k):         calc 507,615 | StockAnalysis 507,620                        (0.00%)
  TTM net income (USD k):      calc 46,227  | StockAnalysis 46,230                         (0.00%)
  TTM FCF (USD k):             calc 27,957  | StockAnalysis 27,956                         (0.00%)
  Cash 2026-10-31 (USD k):     10-Q 9,695   | Q3 release 9,700                             (0.03%)
  Share price 2026-12-18:      Yahoo 19.99  | StockAnalysis 19.99                          (0.00%)
  Shares outstanding:          10-Q cover 11,982,234 | StockAnalysis 11.78M                (0.85%, explained above)

verify-valuation --price 19.99 --eps 3.66 --bvps 12.728 --fcf-per-share 2.333 --dividend 0.92
  PE 5.46x | earnings yield 18.31% | PB 1.57x | ROE 28.76% | P/FCF 8.57x | FCF yield 11.67% | dividend yield 4.60%
verify-valuation --price 19.99 --eps 3.27
  PE 6.11x | earnings yield 16.36%

three-scenario --price 19.99 --eps 2.56 --shares 0.11982234 --growth 0.2475 0.0806 -0.1822 --pe 11 9 6 --years 3 --currency USD
  Bull  25%  11x  EPS 4.97  price 54.7  +173.5%
  Base   8%   9x  EPS 3.23  price 29.1   +45.4%
  Bear -18%   6x  EPS 1.40  price  8.4   -58.0%
  (first run with bull P/E 12x gave $59.6; replaced after the footprint ceiling check)

calc: TTM revenue 353,104 + (529,832 − 375,321) = 507,615 | TTM NI 29,832 + (52,203 − 35,808) = 46,227
      TTM adj NI 46,227 − 5,338 + 482 = 41,371 | TTM EPS 2.40 + (3.99 − 2.73) = 3.66 | adj 2.01 + 1.26 = 3.27
      TTM OCF 61,451 − capex 33,494 = FCF 27,957 | 10-yr avg NI 22,068.1 → $1.84/share
      Reverse DCF: 19.99 × 0.10 × 11.982234 = $23.95M NI → /0.755 = $31.73M pre-tax
      Buybacks since FY2025: $53.8M / 1,230,002 shares = $43.74 avg; value at $19.99 = $24.59M
```

### A.2 `tools/terminal_value.py`

```
audit --currency USD --r 0.10 --roic 0.12 --g 0.0,0.015,0.03 --rf 0.0498 --beta 1.0
      --discrete-risks "mall-traffic-collapse:情景,key-licensor-loss:情景,tariff-shock:情景,
                        securities-class-action:尾部档,asia-supply-cutoff:未建模"
  C1 currency ✓ (r range 9.0–11.5%, g cap 4.0%)
  C2 r−g: 10.0 / 8.5 / 7.0 pp ✓   exit PE 10.0x / 10.3x / 10.7x
  C3 ✓ (warning: asia-supply-cutoff not modelled → written in Limitations)
  【准出】 exit code 0

irr (per-share, 10 years):
  bear  --profit 1.04 --mcap 19.99 --pe 10.0 --payout 0.023  → −4.03%
  base  --profit 4.10 --mcap 19.99 --pe 10.3 --payout 0.046  → +12.37%
  bull  --profit 7.34 --mcap 19.99 --pe 10.7 --payout 0.046  → +19.26%
  at $16: bear −1.34% | base +15.94% | bull +23.00%

flip --r 0.10 --p 0.30,0.50,0.20 --irr10=-4.03,12.37,19.26 --k 0.046
  Δ±2pp: 8% +11.70% (outside range) | 10% +8.83% FAIL | 12% +6.64% (outside range)
  Δ±1pp: 9% +10.15% PASS | 10% +8.83% FAIL | 11% +7.67% FAIL → 【翻转】 sensitive to r
flip at $16 (--irr10=-1.34,15.94,23.00 --k 0.0575), Δ±1pp:
  9% +13.52% PASS | 10% +12.17% PASS | 11% +10.98% FAIL (−0.02 pp)
```

### A.3 Publication Audit

- `tools/report_audit.py`: 282 data points extracted, 30 sampled (15%). **30/30 pass → 【准出】.** Two fixes were made before the pass: (1) the 10-year table now uses two decimals (FY2019 margin 0.46%, not 0.5%); (2) buyback basis note added (StockAnalysis includes tax-withholding purchases).
- `tools/terminal_value.py audit` re-run on the final parameters (r 10%, ROIC 12%, g 0/1.5/3%): **【准出】**, one C3 warning (Asian supply cut-off, in Limitations).

### A.4 Sources

- SEC EDGAR, CIK 0001113809: FY2025 10-K; FY2026 Q1–Q3 10-Q; 8-Ks dated 2025-12-31 (credit agreement), 2026-02-10, 2026-03-11, 2026-03-12 (Q4 results; CEO succession), 2026-05-28, 2026-06-11/12, 2026-08-27, 2026-09-09, 2026-11-12, 2026-12-03; DEF 14A 2026-04-30; Form 4s 2026-06-12 to 2026-12-09; XBRL company facts.
- Yahoo Finance chart API (BBW, ^TNX), 2026-12-18 close.
- StockAnalysis.com (S&P Global data): BBW overview, financials, cash flow, statistics, forecast; MAT, HAS, JAKK, FNKO, 9992.HK overviews.
- [Circana via Spielwarenmesse — global toy market reaches $123B](https://www.spielwarenmesse.de/en/mag/toy-market-news/global-toy-market-reaches-123-billion-as-play-expands-beyond-children/); [Toy Association — global toy industry rebounds in 2025](https://toyassociation.org/PressRoom2/News/2026-News/global-toy-industry-rebounds-in-2025-as-sales-rise-7-percent.aspx); [Circana — U.S. toy industry returns to growth in 2025](https://www.circana.com/post/u-s-toy-industry-returns-to-growth-in-2025-circana-reports)
- [Webull — BBW Q3 2026 earnings call transcript](https://www.webull.com/news/16031316819076096); [Finviz — shares plunge after Q3](https://finviz.com/news/429823/build-a-bear-shares-plunge-247-as-third-quarter-results-miss-estimates-and-full-year-guidance-is-cut)
- [CNN via KRDO — kidulting and Build-A-Bear (teens/adults ~40%)](https://krdo.com/money/cnn-business-consumer/2025/10/10/how-kidulting-helped-make-build-a-bear-a-wall-street-darling/)
- [CNBC — Squishmallows joined Berkshire via Alleghany](https://www.cnbc.com/amp/2023/07/02/how-toy-sensation-squishmallows-joined-warren-buffetts-conglomerate.html)
- Berkshire Hathaway shareholder letters 1979 and 1995; Munger, Harvard School speech, 1986-06-13 (jamesclear.com transcript); repository archives for Duan Yongping and Li Lu.

*This report is for study and research only and is not investment advice.*
