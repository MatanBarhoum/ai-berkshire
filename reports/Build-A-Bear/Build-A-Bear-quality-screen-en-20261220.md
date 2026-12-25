---
title: "Build-A-Bear Quality Screen: Exempt Pass, but 10-Year Net Margin Fails and Recent Results Weaken"
date: 2026-12-20
type: 筛选
---

# Build-A-Bear Quality Screen: Exempt Pass, but 10-Year Net Margin Fails and Recent Results Weaken

**Screen date**: December 20, 2026
**Data cut-off**: FY2025 annual report (10-K, fiscal year ended 2026-01-31, filed 2026-04-16) + FY2026 Q3 quarterly report (10-Q, quarter ended 2026-10-31, filed 2026-12-10). The FY2026 annual report is not yet filed.
**Companies**: 1 — Build-A-Bear Workshop, Inc. (NYSE: BBW; U.S. experiential plush-toy retailer with company-owned stores, e-commerce, franchising and commercial licensing)
**Currency**: USD; table amounts in thousands of USD unless stated otherwise
**Fiscal-year basis**: FY2016–FY2017 ended in late December. From 2018 the fiscal year ends in late January / early February. The 5-week transition period from 2017-12-31 to 2018-02-03 is not included in any year. FY2023 had 53 weeks.
**Data sources**:
1. SEC EDGAR XBRL companyfacts (CIK 0001113809) — revenue, gross profit, net income, pre-tax income, net interest, operating cash flow, capex, shareholders' equity, share count, buybacks, dividends
2. FY2016 10-K consolidated income statement (R4) — fills in FY2016 retail and commercial cost of merchandise sold (the XBRL gross-profit field starts in FY2017)
3. Cross-checks: the company's FY2025 earnings release (revenue $529.8M, pre-tax income $67.2M, Q4 gross margin 55.2%) agrees with this report (Q4 gross margin calculated here: 55.21%). The FY2026 Q3 earnings release (revenue $112.5M, −8.3% YoY, pre-tax income $4.6M) agrees with the 10-Q XBRL. stockanalysis.com (S&P Global data) agrees with this report for FY2021–FY2025 revenue, gross profit, net income, operating cash flow, capex and ROE (deviation < 0.1%; one difference: FY2022 year-end equity $119.12M vs $118.33M in the 10-K, ROE 45.10% vs 45.27%). FY2016–FY2020 has only one source, the SEC filings (the third-party site shows only the last 5 years).
4. Calculation tools: Python `decimal.Decimal` and `tools/financial_rigor.py calc`

---

## Summary Table

| Company | ① ROE | ② FCF | ③ Interest cover | ④ Gross margin | ⑤ OCF/NI | ⑥ Net margin | ⑦ Dilution | Result |
|------|------|------|----------|---------|---------|---------|-------|------|
| Build-A-Bear | ✅ 18.3% | ✅ +$166.9M | ✅ No interest-bearing debt | ✅ 48.8% | ✅ 0.99 | ❌→⚠️ 4.12% (Exemption B) | ✅ −19.6% | **Exempt pass (disputed)** |

In one sentence: 6 metrics pass. Metric ⑥, the 10-year simple-average net margin of 4.12%, is below 5%. BBW meets the conditions of Exemption B as written, so the result is "exempt pass". But the premise of Exemption B ("chooses not to earn") does not match the causes of BBW's past losses. See "Boundary Disputes".

---

## Metric-by-Metric Check

### ① 10-Year Average ROE: ✅ 18.31% (threshold 8%)

| Fiscal year | Net income | Year-end equity | ROE (average equity) |
|------|-------:|-----------:|------:|
| FY2016 | 1,377 | 99,112 | 1.39% |
| FY2017 | 7,916 | 107,315 | 7.67% |
| FY2018 | −17,933 | 94,314 | −17.38% |
| FY2019 | 261 | 88,631 | 0.29% |
| FY2020 | −22,983 | 67,308 | −29.48% |
| FY2021 | 47,265 | 93,683 | 58.72% |
| FY2022 | 47,985 | 118,332 | 45.27% |
| FY2023 | 52,805 | 129,662 | 42.59% |
| FY2024 | 51,785 | 139,082 | 38.54% |
| FY2025 | 52,203 | 155,028 | 35.50% |
| **10-year average** | | | **18.31%** |

- FY2018 opening equity is the transition-period-end (2018-02-03) figure of 112,102.
- On a year-end equity basis, the 10-year average is 15.85%.
- ⚠️ **These 10 years are two completely different periods**: the FY2016–FY2020 five-year average is **−7.50%** (two loss years); the FY2021–FY2025 five-year average is **44.12%**. The average passes only because of the last 5 years.
- Part of the reason the last 5 years' ROE is high is a small denominator: FY2021–FY2025 buybacks of $108.0M plus dividends of $64.8M, a total of $172.9M, equal 69% of net income of $252.0M in the same period.

### ② 5-Year Cumulative Free Cash Flow: ✅ +$166.9M

| Fiscal year | Operating cash flow | Capex | FCF |
|------|---------:|-------:|----:|
| FY2021 | 28,077 | 8,130 | 19,947 |
| FY2022 | 47,276 | 13,634 | 33,642 |
| FY2023 | 64,310 | 18,295 | 46,015 |
| FY2024 | 47,087 | 19,317 | 27,770 |
| FY2025 | 65,052 | 25,545 | 39,507 |
| **Total** | | | **166,881** |

- 10-year (FY2016–FY2025) cumulative FCF is +$174.9M. FCF was negative in two years: FY2016 (−11,237) and FY2018 (−1,667).
- ⚠️ FY2026 first 9 months: operating cash flow $36.66M (prior-year period $40.26M), capex $20.82M (prior-year period $12.87M). TTM FCF is approximately $27.96M, 29% below FY2025's $39.51M. Higher capex is consistent with new-store expansion (estimate).

### ③ Interest Coverage: ✅ Not applicable — no interest-bearing debt

| Period | EBIT (pre-tax income − net interest income) | Net interest | Note |
|------|-----:|-----:|-----|
| FY2023 | 65,400 | +929 (income) | Net interest is income |
| FY2024 | 66,280 | +861 (income) | Net interest is income |
| FY2025 | 66,426 | +801 (income) | Net interest is income |

- Balance sheet at 2026-10-31: total liabilities 181,105 = current liabilities 78,827 + non-current operating lease liabilities 101,220 + other non-current liabilities 1,058. **There is no borrowing line.**
- On the other hand: total operating lease liabilities are $129.4M (weighted discount rate 6.8%), close to shareholders' equity of $152.5M. A retailer's fixed rent is "quasi-debt", and this metric does not cover that risk.
- Cash fell from $26.76M at 2026-01-31 to $9.70M at 2026-10-31 (the earnings release says this was mainly from buybacks and capex).

### ④ Long-Term Gross Margin: ✅ 10-year average 48.82% (threshold 15%)

Basis: gross profit = total revenue − cost of merchandise sold. BBW's cost of merchandise sold includes store occupancy costs such as rent, so its gross margin is not fully comparable with other retailers.

| Fiscal year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|------|------|------|------|------|------|------|------|------|------|------|
| Gross margin | 45.59% | 47.22% | 41.22% | 45.38% | 38.15% | 52.96% | 52.54% | 54.39% | 54.90% | 55.80% |

- 10-year low: 38.15% (FY2020, pandemic store closures).
- FY2026 first 9 months: 57.13% (prior-year period 56.04%). But Q3 alone: 52.76% (prior-year quarter 53.65%).

### ⑤ Operating Cash Flow / Net Income (5-Year Average): ✅ 0.991 (threshold 0.7)

| Fiscal year | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|------|------|------|------|------|------|
| OCF/NI | 0.594 | 0.985 | 1.218 | 0.909 | 1.246 |

- On a 5-year pooled basis: 0.999.
- FY2021 was only 0.594, below the threshold; the next 4 years recovered.

### ⑥ Long-Term Net Margin: ❌ 10-year simple average 4.12% (threshold 5%) → meets Exemption B

| Fiscal year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|------|------|------|------|------|------|------|------|------|------|------|
| Net margin | 0.38% | 2.21% | −5.33% | 0.08% | −9.00% | 11.49% | 10.25% | 10.86% | 10.43% | 9.85% |

- 10-year simple average: **4.12%**, below the threshold.
- Other bases: 10-year pooled (total net income / total revenue) 5.46%; last-5-year average 10.58%; first-5-year average −2.33%.
- FY2026 TTM (through Q3) net margin: 9.11%.

**Exemption B check**:
1. Gross margin > 30%: ✅ 10-year average 48.82%, low 38.15%
2. Net margin ≥ 5% in the last 2 years: ✅ FY2024 10.43%, FY2025 9.85%

→ Exemption B is met as written.

### ⑦ 5-Year Share Count Change: ✅ −19.60% (shrinkage)

| Date | Shares outstanding |
|------|------:|
| 2021-01-30 (end of FY2020) | 15,930,958 |
| 2026-01-31 (end of FY2025) | 12,808,954 |
| 2026-10-31 (end of FY2026 Q3) | 12,232,982 |
| 2026-12-09 (10-Q cover page) | 11,982,234 |

- Over 5 years the share count **fell** 19.60%; from 2021-10-30 to 2026-10-31 it fell 24.94%.
- On the other hand: from FY2016 to FY2021 the share count rose from 15.52M to 16.15M (+4.1%, mainly from stock compensation). Continuous buybacks started only after 2022.

---

## Passed Companies (0)

None (did not pass all 7 metrics).

## Excluded Companies (0)

None.

## Exempt-Pass Companies (1)

| Company | Exemption | Data | Reason |
|------|---------|---------|---------|
| Build-A-Bear | Exemption B (metric ⑥) | 10-year average net margin 4.12%; average gross margin 48.82%; FY2024/FY2025 net margin 10.43%/9.85% | Gross margin > 30% and net margin > 5% in the last 2 years; conditions met as written |

## Boundary Disputes

**1. The premise of Exemption B does not match the facts (most important)**
- The logic of Exemption B is "able to earn, but chooses not to (reinvestment)". The model case is Amazon.
- BBW's low net margin in the first 5 years was not caused by deliberate reinvestment: FY2018 loss of $17.93M, FY2020 loss of $22.98M (pandemic store closures); FY2016 and FY2019 net margins were close to 0. The data shows a problem of earning power, not a strategic choice.
- Conclusion: **the exemption passes as written, but metric ⑥ shows a real defect**. Without the exemption, BBW would be excluded. Readers should treat it as a "boundary company", not a "first-class company".

**2. One turning point splits the 10 years in two**
- From FY2021, revenue rose from $255M to $530M, net margin went from losses to about 10%, and ROE rose to 35%–59%.
- On the other hand: the turnaround is only 5 years old and has not yet gone through a full consumer downturn. The FY2016–FY2020 state is closer to the longer-term norm (XBRL data: in FY2009–FY2013, four of five years were losses).
- Uncertain: how much of the last 5 years' improvement is durable (commercial licensing, franchise expansion, e-commerce) and how much came from the 2021–2023 consumer boost and movie-driven IP demand. This screen cannot answer that.

**3. The latest data is weakening (facts)**
- FY2026 Q3 revenue fell 8.3% YoY; pre-tax income was $4.6M (prior-year quarter $10.7M); pre-tax margin 4.1% (prior-year quarter 8.7%).
- The company cut FY2026 revenue guidance from $500–525M to $475–490M. Management attributed this to consumer pressure, inconsistent product performance, and lower licensed-IP demand against FY2025's movie-driven high base.
- Tariffs: the FY2025 annual results said the tariff impact was approximately $11M.
- At the guidance midpoint of $482.5M, FY2026 revenue would fall about 9% YoY, the first decline since FY2020 (estimate).

**4. Lease leverage**
- There are no borrowings, but operating lease liabilities are $129M. When revenue falls, fixed rent amplifies the profit decline. This is the same structure as in the FY2018 and FY2020 loss years.

**5. Uncertain / insufficient data**
- FY2026 Q4 (the holiday quarter, the largest profit contributor of the year) is not yet reported.
- This screen does not split profit contribution among commercial licensing, franchising and company-owned stores.

---

## Master Commentary

> "Turnarounds seldom turn." — Warren Buffett

BBW is a company that has already "turned": 5 years of steady profit, and buybacks that shrank the share count by about a fifth. The problem is that 5 years are not enough to prove it will not turn back, and FY2026 Q3 is the first warning sign.

> "Invert, always invert." — Charlie Munger

Ask the reverse: what would send BBW back to its FY2016–FY2020 state? The answer is "falling store traffic + unchanged fixed rent + fading IP demand". All three showed early signs in FY2026 Q3.

---

## Limitations

This set of metrics can exclude companies that are "definitely not good", but passing the screen does not mean "definitely good". BBW still needs further research:
- Whether demand for experiential retail is durable, and how much of the post-FY2021 improvement is structural
- Whether buybacks are still sensible with cash down to $9.7M (suggest `/capital-allocation`)
- Whether the current valuation is reasonable (this report does not cover share price or valuation)
- Dependence on licensed IP, and tariff costs

Screening out the bad is the first step, not the last.

*This report is for study and research only and is not investment advice.*
