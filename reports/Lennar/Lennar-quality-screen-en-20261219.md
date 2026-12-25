---
title: "Lennar Quality Screen: Boundary Pass, Cash Conversion Needs Re-check"
date: 2026-12-19
type: 筛选
---

# Lennar Quality Screen: Boundary Pass, Cash Conversion Needs Re-check

**Screen date**: December 19, 2026
**Data cut-off**: FY2026 earnings release (8-K, filed 2026-12-16, fiscal year ended 2026-11-30) + FY2025 annual report (10-K, filed 2026-01-28) + FY2026Q3 quarterly report (10-Q, filed 2026-10-02). The FY2026 10-K (with the full-year cash flow statement) is not yet filed; expected January 2027.
**Companies**: 1 — Lennar Corporation (NYSE: LEN / LEN.B; the second-largest U.S. homebuilder, with mortgage finance and multifamily segments)
**Currency**: USD; table amounts in thousands of USD unless stated otherwise
**Data sources**:
1. SEC EDGAR XBRL companyfacts (CIK 0000920760) — net earnings, stockholders' equity, operating cash flow, capex, total revenues, income tax, buybacks
2. Lennar 10-K filings (FY2016–FY2025, 10 filings) — home sales revenue and cost, interest expense detail, cover-page share counts
3. Lennar FY2026Q4 8-K Exhibit 99.1 — FY2026 income statement, EBIT table, year-end equity, home sales gross margin
4. Cross-check: Macrotrends November TTM ROE (FY2016–FY2024, 10.6%–21.75%) moves in the same direction as this report; the gap comes from average vs. year-end equity. Lennar's own FY2025 release reports a 17.7% home sales gross margin and about $2.1B net earnings, which match this report
5. Calculation tools: Python `decimal.Decimal` and `tools/financial_rigor.py calc`

---

## Summary Table

| Company | ① ROE | ② FCF | ③ Interest coverage | ④ Gross margin | ⑤ OCF/NI | ⑥ Net margin | ⑦ Dilution | Result |
|------|------|------|----------|---------|---------|---------|-------|------|
| Lennar | ✅ 13.8% | ✅ +$13.02B | ✅ 6.0x | ✅ 21.7% | ⚠️ 0.66 / 0.72 | ✅ 9.5% | ✅ −21% | **Boundary pass** |

- ⑤ is the only disputed rule: the mean of the 5 annual ratios is 0.66 (below 0.7); the 5-year cumulative ratio is 0.72; the full-cycle cumulative ratio (FY2008–FY2025) is 0.77. See rule ⑤ and "Boundary Issues".
- No exemption rule applies to rule ⑤. This report calls it a boundary pass based on note 4 of the skill (for cyclical industries, use full-cycle averages). It is not an unconditional pass.
- ④, ⑥ and ③ pass on long-term averages, but the FY2026 single-year values are below or near the thresholds (gross margin 14.7%, net margin 2.75%, Q4 interest coverage 1.18x).

---

## Rule-by-Rule Test

### ① 10-year average ROE: ✅ 13.82% (threshold 8%)

| Fiscal year | Net earnings (attributable to Lennar) | Year-end equity | ROE (average equity) |
|------|-------:|-----------:|------:|
| 2017 | 810,480 | 7,872,317 | 10.88% |
| 2018 | 1,695,831 | 14,581,535 | 15.11% |
| 2019 | 1,849,052 | 15,949,517 | 12.11% |
| 2020 | 2,465,036 | 17,994,856 | 14.52% |
| 2021 | 4,430,111 | 20,816,425 | 22.83% |
| 2022 | 4,614,125 | 24,100,500 | 20.55% |
| 2023 | 3,938,511 | 26,580,664 | 15.54% |
| 2024 | 3,932,533 | 27,870,135 | 14.44% |
| 2025 | 2,078,179 | 21,959,417 | 8.34% |
| 2026 | 831,984 | 21,437,733 | 3.83% |
| **10-year mean** | | | **13.82%** |

- Year-end equity basis: 10-year mean 12.99%. FY2016–FY2025 window (excluding FY2026): 14.87%.
- ⚠️ **Sharp drop in the last two years**: FY2025 8.34%, FY2026 3.83% (the 10-year low). Equity fell $5.91B in FY2025, mainly because of the February 2025 Millrose spin-off (about 80% of Millrose shares distributed to stockholders). The smaller denominator means the FY2025–FY2026 ROE readings are, if anything, on the high side.
- FY2018 equity roughly doubled because Lennar acquired CalAtlantic in a stock deal.
- **Cycle note**: In the last trough, Lennar lost money in FY2008 and FY2009 (−$1.109B and −$0.417B); FY2010–FY2011 net earnings were below $0.1B each year. Unlike NVR, Lennar **did not stay profitable** in the last trough.

### ② 5-year cumulative free cash flow: ✅ +$13.02B

| Fiscal year | Operating cash flow | Capex | FCF |
|------|---------:|-------:|----:|
| 2021 | 2,532,774 | 65,172 | 2,467,602 |
| 2022 | 3,265,668 | 57,214 | 3,208,454 |
| 2023 | 5,179,738 | 99,799 | 5,079,939 |
| 2024 | 2,403,379 | 171,503 | 2,231,876 |
| 2025 | 216,812 | 188,629 | 28,183 |
| **Total** | | | **13,016,054** |

- 10-year (FY2016–FY2025) cumulative FCF: $21.39B; FCF was positive in every year.
- ⚠️ FY2025 FCF was only $0.03B. FY2026 9-month operating cash flow was **−$0.822B** (prior-year period −$1.543B), because inventories rose $1.7B and land option deposits rose $0.795B (10-Q). Even with the FY2026 9-month figure included, cumulative operating cash flow for FY2022–FY2025 plus 9M FY2026 is +$10.24B. The result does not change.
- Basis: homebuilders record land purchases in operating cash flow (inventory), not capex. So this FCF already deducts land spending.

### ③ Interest coverage: ✅ FY2026 5.98x (threshold 2x)

Basis: EBIT = net earnings attributable + income taxes + interest expense recognized in the period (the same definition as Lennar's 8-K). Lennar capitalizes homebuilding interest into inventory and expenses it through cost of sales when homes close, so the denominator is interest expense recognized in the period. As a conservative check, the last column uses interest incurred in the period. Warehouse-line interest in the mortgage segment sits in Financial Services costs and is not included.

| Fiscal year | EBIT | Interest expense recognized | Coverage | Using interest incurred |
|------|-----:|-----:|-----:|-----:|
| 2023 | 5,437,417 | 257,893 | 21.1x | 29.0x |
| 2024 | 5,329,778 | 179,992 | 29.6x | 41.2x |
| 2025 | 2,958,560 | 174,818 | 16.9x | 16.0x |
| 2026 | 1,327,142 | 221,795 | **6.0x** | **5.4x** |

- FY2016–FY2022 coverage ranged from 5.4x to 20.1x; the 10-year low was 5.42x (FY2017).
- ⚠️ **FY2026Q4 alone**: EBIT $76.9M, interest expense $65.4M, **1.18x** — below 2x for the quarter. FY2027Q1 gross margin guidance is about 11% (below Q4's 12.2%), so quarterly coverage may stay near the line.
- Balance sheet: at FY2026 year-end, cash $1.3B, no revolver borrowings, homebuilding debt to total capital 16.6% (8-K). In October 2026 Lennar issued $600M of new senior notes (coupons 5.70% and 5.95%).

### ④ Long-term gross margin: ✅ 10-year mean 21.73% (threshold 15%)

Basis: **home sales gross margin** = (home sales revenue − cost of homes sold) / home sales revenue. Excludes SG&A; includes amortized capitalized interest and inventory impairments. FY2017–FY2018 use the percentages disclosed in the 10-K; FY2019 onward are calculated from 10-K/8-K revenue and cost.

| Fiscal year | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|------|------|------|------|------|------|------|------|------|------|------|
| Gross margin | 22.10% | 19.60% | 20.60% | 22.78% | 26.77% | 27.54% | 23.29% | 22.27% | 17.68% | **14.68%** |

- 5-year mean (FY2022–FY2026): 21.09%.
- ⚠️ **FY2026 alone is 14.68%, below the 15% threshold** (15.6% excluding $263M of inventory impairments). Q4 was 12.2%; FY2027Q1 guidance is about 11%.
- FY2018's 19.6% includes CalAtlantic purchase accounting (21.8% excluding it).
- Peer comparison: in the same period PulteGroup's 2026Q3 gross margin was 24.8% and D.R. Horton's FY2026Q4 was 19.5% (see `reports/住宅建造-funnel-20261219.md`). Part of Lennar's lower margin comes from its "volume over price" strategy: FY2026 sales incentives were 12.9% of revenue (8-K).

### ⑤ Operating cash flow / net income (5-year mean): ⚠️ 0.662 (threshold 0.7)

| Fiscal year | 2021 | 2022 | 2023 | 2024 | 2025 |
|------|------|------|------|------|------|
| OCF/NI | 0.572 | 0.708 | 1.315 | 0.611 | **0.104** |

| Method | Value | vs. 0.7 |
|---------|-----:|:---:|
| Mean of 5 annual ratios (FY2021–FY2025; same method as the NVR report) | **0.662** | ❌ |
| 5-year cumulative (total OCF / total net earnings) | 0.716 | ✅ (boundary) |
| 5-year cumulative, net earnings including noncontrolling interests | 0.710 | ✅ (boundary) |
| Mean of 10 annual ratios (FY2016–FY2025) | 0.858 | ✅ |
| 10-year cumulative (FY2016–FY2025) | 0.840 | ✅ |
| Full-cycle cumulative (FY2008–FY2025, includes the financial-crisis trough and the 2021–2022 peak) | 0.770 | ✅ |

- **Fact**: Under the skill's literal method (5-year mean), Lennar fails. The result depends on the method.
- The main drag on the 5-year mean is FY2025's 0.104. In the first 9 months, land option deposits rose $1.2B (mainly option contracts with Millrose) and accounts payable fell $0.978B (10-Q). This is a one-time working-capital use during the move from owned land to optioned land. **Speculation**: it will not repeat every year, but the data cannot yet prove this.
- On the other hand: FY2026 9-month operating cash flow was still −$0.822B, and option deposits rose another $0.795B. Under the "land-light" model, deposits and option maintenance fees keep tying up cash. This cannot be ruled out until the FY2026 10-K is out.
- **Re-check condition**: If the window rolls to FY2022–FY2026, FY2026 OCF/NI must be ≥ 0.762 (full-year operating cash flow ≥ about $634M, which requires Q4 alone ≥ about $1.456B) for the 5-year mean to return to 0.7. FY2025Q4 operating cash flow alone was about $1.759B, so this is possible but not certain. Re-check when the FY2026 10-K is filed.

### ⑥ Long-term net margin: ✅ 10-year mean 9.54% (threshold 5%)

Basis: net earnings attributable to Lennar / total revenues.

| Fiscal year | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|------|------|------|------|------|------|------|------|------|------|------|
| Net margin | 6.41% | 8.24% | 8.31% | 10.96% | 16.33% | 13.70% | 11.50% | 11.10% | 6.08% | **2.75%** |

- ⚠️ **FY2026 alone is 2.75%, below 5%**. Excluding mark-to-market losses on technology investments, inventory impairments and one-time Financial Services items, adjusted net earnings were about $1.1B (company figure), a net margin of about 3.6% (**estimate**) — still below 5%.
- Net margin rose from 2018, partly because the U.S. corporate tax rate fell from 35% to 21%.

### ⑦ 5-year share count growth: ✅ −21.01% (shrinking)

| Date | Class A + Class B shares outstanding |
|------|------:|
| 2020-12-31 (FY2020 10-K cover) | 312,681,066 |
| 2025-12-31 (FY2025 10-K cover) | 246,986,755 |

- Shares outstanding **fell** 21.01% in 5 years; basic weighted shares fell 22.56%, from 309.4M (FY2020) to 239.6M (FY2026).
- FY2021–FY2025 buybacks totaled $7.72B, equal to 40.6% of net earnings in the same period ($18.99B). In FY2026 Lennar repurchased 10M shares for $940M.
- Of the reduction, 8.05M shares came from the November 2025 Millrose exchange offer (Lennar Class A shares exchanged for Millrose shares), not from cash buybacks.

---

## Companies That Passed (0)

None (Lennar did not pass all 7 rules without dispute).

## Companies Excluded (0)

None.

## Companies Passed by Exemption (0)

None. None of the three exemptions applies: Exemption A (listed for less than 10 years) and Exemptions B and C (gross margin > 30%, or ROE > 20% with OCF/NI > 1.0) do not fit Lennar, and none of them covers rule ⑤.

## Boundary Issues

**Conclusion: boundary pass.** The long-term values for 6 of the 7 rules clearly pass. Rule ⑤ fails under the literal method and passes under the cumulative and full-cycle methods.

**1. Evidence for "pass" (facts)**
- 10-year average ROE 13.8%; 10-year cumulative FCF $21.4B with every year positive; share count down 21% in 5 years.
- Full-cycle (FY2008–FY2025) cumulative OCF/NI is 0.77, above the threshold. Note 4 of the skill says cyclical industries must use full-cycle averages, not single years.
- Solid balance sheet: homebuilding debt to total capital 16.6% at FY2026 year-end; 97% of 488,000 homesites are controlled through options and purchase contracts rather than owned (8-K).

**2. Evidence for "exclude" (counter-arguments)**
- Under the skill's literal method, rule ⑤ is 0.662 < 0.7. Applied strictly, Lennar should be excluded.
- **Current-year values are below or near three thresholds**: FY2026 gross margin 14.68% (< 15%), net margin 2.75% (< 5%), ROE 3.83% (< 8%); Q4 interest coverage 1.18x (< 2x). The long-term averages pass because of the boom years FY2021–FY2024.
- Lennar lost money in FY2008–FY2009, so its earnings had no floor in a deep downturn. In the FY2026Q4 release, management said the market "continued to materially deteriorate". FY2027 delivery guidance is about 70,000 homes (FY2026: 77,670).
- Peer comparison: over the same window NVR passed all 7 rules without dispute (5-year mean OCF/NI 0.937, 10-year ROE 39.9%). Lennar's quality is clearly below the top tier of its peers.

**3. Uncertain / data gaps**
- FY2026 full-year operating cash flow is not yet published (10-K expected January 2027). This is the one number that decides rule ⑤.
- The rule ④ basis covers home sales only, not Financial Services (which has higher margins). A consolidated gross margin including Financial Services would be slightly higher; the conclusion does not change.
- This screen does not split how much of the margin decline comes from sales incentives and how much from higher holding costs on optioned land. Management said optioned homesites are being held "materially longer", which raised land costs.

---

## Master Commentary

> "Time is the friend of the wonderful business, the enemy of the mediocre." — Warren Buffett

Lennar's 10-year data shows it earns a lot in good years and close to nothing in bad years. Its results are driven by the housing cycle; it is not a business that time works for. Berkshire kept adding to Lennar in 2026 (see section 6.7 of the homebuilder funnel report). **Speculation**: the logic is a cyclical entry at a low price-to-book, not a "first-class company" judgment — the two should not be confused.

> "Invert, always invert." — Charlie Munger

Invert the question: what would get Lennar excluded? FY2026 full-year operating cash flow below about $634M. That number will be out in January 2027.

---

## Limitations

These rules can exclude companies that are clearly not first-class, but passing does not mean a company is good. Lennar is a **boundary pass**. Next research priorities:
- January 2027 FY2026 10-K: re-check rule ⑤ (full-year operating cash flow ≥ about $634M)
- True cost of the "land-light" option model: option deposits, maintenance fees, impairment risk (suggested: `/capital-allocation`)
- Whether the "volume over price" strategy can protect cash flow in a downturn (suggested: `/management-deep-dive`)
- Whether the current valuation is reasonable (this report does not cover price or valuation; the homebuilder funnel report gives P/B about 0.71 and normalized P/E 5.1)

Screening out the weak is the first step, not the last. This report is for learning and research only and is not investment advice.

---

## Appendix: Data Sources

- SEC XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000920760.json
- FY2026Q4 8-K Exhibit 99.1: https://www.sec.gov/Archives/edgar/data/920760/000162828026079770/ex991-20261130x8kq4.htm
- FY2025 10-K: https://www.sec.gov/Archives/edgar/data/920760/000162828026003870/len-20251130.htm
- FY2026Q3 10-Q: https://www.sec.gov/Archives/edgar/data/920760/000162828026064557/len-20260831.htm
- FY2016–FY2024 10-Ks: SEC EDGAR, CIK 920760 (accession 0001628280-17-000327 through 0001628280-25-002404)
- FY2025 earnings release (cross-check): https://investors.lennar.com/press-releases/2025/12-16-2025-213022894
- Macrotrends ROE (cross-check): https://macrotrends.net/stocks/charts/LEN/lennar/roe
