---
title: "T-Mobile US Quality Screen: Pass on All 7 Metrics, but the Sprint Years (2020–2022) Would Have Failed on Their Own"
date: 2026-12-25
type: 筛选
---

# T-Mobile US Quality Screen: Pass on All 7 Metrics, but the Sprint Years (2020–2022) Would Have Failed on Their Own

**Screen date**: December 25, 2026
**Data cut-off**: FY2025 annual report (10-K, year ended 2025-12-31, filed 2026-02-11) + FY2026 Q3 quarterly report (10-Q, quarter ended 2026-09-30, filed 2026-10-28). The FY2026 annual report is not yet filed (expected around February 2027).
**Companies**: 1 — T-Mobile US, Inc. (NASDAQ: TMUS; U.S. wireless and home-internet carrier, majority shareholder Deutsche Telekom)
**Currency**: USD; table amounts in millions of USD unless stated otherwise
**Fiscal-year basis**: calendar year
**Data sources**:
1. SEC EDGAR XBRL companyfacts (CIK 0001283699) — all figures in the tables below unless another source is named. When a figure was filed more than once, this report uses the latest filed value.
2. stockanalysis.com (S&P Global data, last updated 2026-10-28) — cross-check for FY2021–FY2025 and TTM. Net income, operating cash flow, capex, FCF, intangible purchases, equity, total assets, share count, ROE and ROA all agree with this report. Interest expense agrees for FY2023–FY2025 (the years that were checked).
3. companiesmarketcap.com and Wikipedia — cross-check for FY2016–FY2020 revenue (deviation below 1%). Wikipedia also agrees on FY2018–FY2020 net income; for FY2016–FY2017 it shows net income after $55M of preferred dividends.
4. T-Mobile FY2017 earnings release (via search summary) — $2.2B tax-reform benefit in 2017 net income
5. Calculation tools: Python `decimal.Decimal` and `tools/financial_rigor.py`

**Source gaps**: the full text of the 10-K, 10-Q and 8-K filings could not be opened (sec.gov and t-mobile.com refused automated access). FY2016–FY2020 equity, operating profit and operating cash flow have SEC data as the only source.

---

## Summary Table

| Company | ① ROE | ② FCF | ③ Interest cover | ④ Gross margin | ⑤ OCF/NI | ⑥ Net margin | ⑦ Dilution | Result |
|------|------|------|----------|---------|---------|---------|-------|------|
| T-Mobile US | ✅ 11.9% | ✅ +$44.6B | ✅ 4.8x (FY2022 low: 1.95x) | ✅ 58.4% | ✅ 3.56 | ✅ 7.8% | ✅ −10.9% | **Pass** |

In one sentence: all 7 metrics pass and no exemption is necessary, but ROE and net margin pass with a moderate margin only, and the pass depends on the strong results since 2023.

---

## Metric-by-Metric Check

### ① 10-Year Average ROE: ✅ 11.90% (threshold 8%)

| Fiscal year | Net income | Year-end equity | ROE (average equity) | ROA (average assets) |
|------|-------:|-----------:|------:|------:|
| FY2016 | 1,460 | 18,236 | 8.39% | 2.28% |
| FY2017 | 4,536 | 22,559 | 22.24% | 6.65% |
| FY2018 | 2,888 | 24,718 | 12.22% | 4.04% |
| FY2019 | 3,468 | 28,789 | 12.96% | 4.35% |
| FY2020 | 3,064 | 65,344 | 6.51% | 2.13% |
| FY2021 | 3,024 | 69,102 | 4.50% | 1.49% |
| FY2022 | 2,590 | 69,656 | 3.73% | 1.24% |
| FY2023 | 8,317 | 64,715 | 12.38% | 3.97% |
| FY2024 | 11,339 | 61,741 | 17.93% | 5.46% |
| FY2025 | 10,992 | 59,203 | 18.18% | 5.15% |
| **10-year average** | | | **11.90%** | **3.68%** |

- FY2015 year-end equity (opening value) is 16,557. On a year-end equity basis, the 10-year average is 11.44%.
- ⚠️ FY2017 includes a one-time tax benefit of $2.2B. Without it, FY2017 ROE is approximately 11.5% and the 10-year average is approximately **10.8%**. This is still a pass.
- ⚠️ Three years in a row (FY2020–FY2022) are below 8%. Merger costs decreased profit, and the shares issued for Sprint ($33.5B) more than doubled equity.
- ⚠️ Part of the recent increase comes from leverage. Buybacks cut equity from $69.7B (2022) to $56.3B (2026-09-30), while total debt including leases rose from $113.1B to $119.0B. ROA of about 5% and third-party ROIC of 8.57% (FY2025, stockanalysis) show a more moderate business than ROE of 18%.
- TTM (through Q3 2026) ROE: 19.35%.

### ② 5-Year Cumulative Free Cash Flow: ✅ +$44.6B

| Fiscal year | Operating cash flow | Capex | FCF | Spectrum and other intangibles | FCF after spectrum |
|------|---------:|-------:|----:|----:|----:|
| FY2021 | 13,917 | 12,326 | 1,591 | 9,366 | −7,775 |
| FY2022 | 16,781 | 13,970 | 2,811 | 3,331 | −520 |
| FY2023 | 18,559 | 9,801 | 8,758 | 1,010 | 7,748 |
| FY2024 | 22,293 | 8,840 | 13,453 | 3,471 | 9,982 |
| FY2025 | 27,950 | 9,955 | 17,995 | 2,568 | 15,427 |
| **Total** | **99,500** | **54,892** | **44,608** | **19,746** | **24,862** |

- A wireless carrier cannot operate without spectrum, so **+$24.9B is the more realistic 5-year figure**. It is also a pass. After finance-lease payments of $6.2B, it is +$18.7B.
- ⚠️ **FY2025 growth is overstated by a classification effect.** Until FY2024, some customer-receivable collections were reported as investing cash flow ($3,579M in FY2024). In FY2025 this line is zero. If FY2024 is adjusted for it, FY2025 operating cash flow grew approximately 8%, not 25%. (The amounts are facts. The link between the two is an inference, because the 10-K text was not available.)
- The same effect makes FY2021–FY2024 FCF look too low. If those receipts are added back, 5-year FCF after spectrum is approximately +$42.2B.
- ⚠️ FY2016–FY2020 cumulative FCF on the reported basis was **−$6.9B**, before spectrum. With the receivable collections ($20.1B) it was positive, but spectrum then cost $12.2B more.
- Shareholder returns FY2021–FY2025: buybacks $37.3B + dividends $8.2B = $45.4B. This is more than FCF after spectrum on either basis. Total debt including leases rose from $109.2B (end of 2021) to $123.6B (end of 2025).
- TTM (through Q3 2026): FCF $18.65B; after spectrum $17.76B.

### ③ Interest Coverage: ✅ FY2025 4.84x (threshold 2x)

| Fiscal year | Operating profit (EBIT) | Interest expense | Coverage |
|------|-----:|-----:|-----:|
| FY2016 | 4,050 | 1,730 | 2.34x |
| FY2017 | 4,888 | 1,671 | 2.93x |
| FY2018 | 5,309 | 1,357 | 3.91x |
| FY2019 | 5,722 | 1,135 | 5.04x |
| FY2020 | 6,636 | 2,701 | 2.46x |
| FY2021 | 6,892 | 3,342 | 2.06x |
| FY2022 | 6,543 | 3,364 | ⚠️ **1.95x** |
| FY2023 | 14,266 | 3,335 | 4.28x |
| FY2024 | 18,010 | 3,411 | 5.28x |
| FY2025 | 18,279 | 3,774 | 4.84x |
| TTM Q3 2026 | 19,384 | 4,129 | 4.69x |

- FY2016–FY2019 interest includes interest paid to affiliates (Deutsche Telekom). FY2020 and later is the reported "interest expense, net" line.
- The rule uses the latest year, so this is a pass. FY2022 alone would fail. Without the $1,087M disposal loss and the $477M impairment in that year, FY2022 cover is 2.41x.
- ⚠️ Cover has decreased since FY2024 (5.28x → 4.69x), because interest increased faster than operating profit.
- Total debt including leases: $119.0B at 2026-09-30, 2.11x equity, approximately 2.9x EBITDA (stockanalysis).

### ④ Long-Term Gross Margin: ✅ 10-year average 58.42% (threshold 15%)

| Fiscal year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|------|------|------|------|------|------|------|------|------|------|------|
| Before D&A | 55.85% | 56.39% | 57.62% | 58.84% | 58.67% | 54.31% | 54.50% | 61.57% | 63.57% | 62.89% |
| After all D&A | 39.20% | 41.65% | 42.65% | 44.14% | 37.98% | 33.86% | 37.34% | 45.26% | 47.70% | 47.59% |

- T-Mobile does not report gross profit. Here it is revenue minus cost of services and cost of equipment sales. From FY2018 these costs are derived: total operating expenses minus SG&A, D&A, impairment and disposal gains or losses.
- Cross-check: stockanalysis shows 63.17% for FY2025 and 63.79% for FY2024. Its FY2021–FY2023 values are higher (56.85%, 59.77%, 62.39%), because it shows merger costs on a separate line.
- ⚠️ The company excludes D&A from its cost lines. For a network business the "after all D&A" row is the more conservative view: 10-year average 41.74%, low 33.86%. This is also a clear pass.

### ⑤ Operating Cash Flow / Net Income (5-Year Average): ✅ 3.56 (threshold 0.7)

| Fiscal year | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|------|------|------|------|------|------|
| OCF/NI | 4.602 | 6.479 | 2.231 | 1.966 | 2.543 |

- 5-year pooled basis: 2.74.
- The ratio is high mainly because D&A is large ($13.5B in FY2025, more than net income). It shows that profit is backed by cash, but not that the cash is free: capex and spectrum use much of it.

### ⑥ Long-Term Net Margin: ✅ 10-year average 7.79% (threshold 5%)

| Fiscal year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|------|------|------|------|------|------|------|------|------|------|------|
| Net margin | 3.89% | 11.17% | 6.67% | 7.71% | 4.48% | 3.77% | 3.25% | 10.59% | 13.93% | 12.45% |

- 10-year pooled: 8.04%. Without the 2017 tax benefit, the 10-year average is 7.25%.
- ⚠️ 4 of 10 years are below 5% (FY2016, FY2020, FY2021, FY2022).
- ⚠️ Net margin decreased from 13.93% (FY2024) to 12.45% (FY2025) and 12.05% (TTM Q3 2026).

### ⑦ 5-Year Share Count Change: ✅ −10.86% (shrinkage)

| Date | Shares outstanding |
|------|------:|
| 2015-12-31 | 818,391,219 |
| 2019-12-31 | 856,905,400 |
| 2020-12-31 (after Sprint) | 1,241,805,706 |
| 2025-12-31 | 1,106,930,661 |
| 2026-10-23 (10-Q cover page) | 1,059,272,571 |

- From 2020-12-31 to 2026-10-23 the share count decreased 14.70%.
- Window check: a 2019–2024 window shows **+33.57%**, and a 2015–2025 window shows +35.26%. The increase occurred in 2020, when T-Mobile issued shares to buy Sprint. The rule excludes merger-related issuance, so this is not a fail.

---

## Passed Companies (1)

| Company | Note |
|------|------|
| T-Mobile US | All 7 metrics pass; no exemption necessary |

## Excluded Companies (0)

None.

## Exempt-Pass Companies (0)

None.

## Boundary Disputes

**1. One company, two different records (fact)**

| Metric | FY2020–FY2022 average | FY2023–FY2025 average | Threshold |
|------|------:|------:|------:|
| ROE | 4.91% | 16.16% | 8% |
| Net margin | 3.83% | 12.32% | 5% |
| Interest cover | 2.15x | 4.80x | 2x |

- The first period has the cost of the Sprint merger. The second period has the benefits.
- On the other hand: the result since 2023 is only three years long. If margins return to FY2016–FY2019 levels (average net margin 7.36%), the company still passes, but as an average business and not as a first-class one.

**2. Competition can test the new margins (fact + uncertainty)**
- SpaceX plans its own mobile service by the end of 2027, according to press reports. On the other hand, Raymond James upgraded the stock in October 2026 and said that these fears are too large.
- Uncertain: the effect on prices and churn. This screen looks only at the past and cannot measure this risk.

**3. Leverage is a choice (fact + opinion)**
- In the first 9 months of 2026, buybacks and dividends were $12.9B, against FCF of $14.5B. The CEO expects up to $15B of returns in 2027 and keeps capital for spectrum auctions (Seeking Alpha, 2026-12-07).
- Opinion: interest cover of 4.7x is sufficient today, but a large auction plus continued buybacks would decrease it.

**4. Majority shareholder (fact + low confidence)**
- Press reports in 2026 describe a possible merger with Deutsche Telekom. T-Mobile's CEO did not comment. No official announcement was found. Minority holders would depend on the terms.

**5. Insufficient data**
- An 8-K filed 2026-12-08 reports a director or officer change (Item 5.02). Its content could not be read.
- The FY2025 split between cost of services and cost of equipment sales could not be confirmed.

---

## Master Commentary

In his 2007 shareholder letter, Warren Buffett described the worst type of business: it grows fast, needs much capital for that growth, and then earns almost nothing.

Opinion: from FY2016 to FY2022, T-Mobile was near this description, with fast growth, large spectrum purchases and thin profit. Since FY2023 the data shows a different business: capex is below its FY2022 peak and FCF after spectrum is $15.4B. The open question is how long this phase continues before the next large investment cycle.

> "Invert, always invert." — Charlie Munger

What would make T-Mobile fail this screen? The data shows a real example, not a theory: FY2022, when a large acquisition and high network investment pushed ROE to 3.73%, net margin to 3.25% and interest cover to 1.95x at the same time. Another transaction of that size is the primary risk to monitor.

---

## Limitations

This set of metrics can exclude companies that are "definitely not good", but a pass does not mean "definitely good". T-Mobile still needs further research:
- Whether the margins since 2023 are permanent, or the peak after the merger benefits
- Whether buybacks at recent prices, partly funded by debt, create value (suggest `/capital-allocation`)
- The threat from satellite and cable competitors
- The interests of Deutsche Telekom compared with those of minority holders
- Whether the current valuation is reasonable (this report does not cover share price or valuation)

Screening out the bad is the first step, not the last.

*This report is for study and research only and is not investment advice.*

---

**Source links**: [SEC XBRL companyfacts](https://data.sec.gov/api/xbrl/companyfacts/CIK0001283699.json) · [stockanalysis.com financials](https://stockanalysis.com/stocks/tmus/financials/) · [stockanalysis.com ratios](https://stockanalysis.com/stocks/tmus/financials/ratios/) · [companiesmarketcap revenue](https://companiesmarketcap.com/t-mobile-us/revenue/) · [T-Mobile FY2017 release](https://www.t-mobile.com/news/press/tmus-q4-2017-earnings) · [Seeking Alpha, 2027 returns](https://seekingalpha.com/news/4680127-t-mobile-ceo-sees-up-to-15b-in-2027-shareholder-returns-continued-growth-leadership) · [Broadband Breakfast, Deutsche Telekom reports](https://broadbandbreakfast.com/t-mobile-ceo-no-comment-on-deutsche-telekom-merger-rumors.md) · [PhoneArena, SpaceX plans](https://www.phonearena.com/news/spacex-buy-t-mobile_id181419) · [StreetInsider, Raymond James upgrade](https://www.streetinsider.com/entities/Mark+Zuckerberg/TMUS)
