---
name: capital-allocation
description: "Buffett Capital Allocation Scorecard & Owner Earnings Audit: forensic 5-10Y cash-deployment waterfall, Buffett 1986 Owner Earnings (reconciled net of SBC), Buffett 1984 $1 Test with multiple-expansion decomposition, Incremental ROIC (ROIIC), Buyback Timing & Anti-Dilution Audit, and Napkin-Math Obviousness Test using exact Decimal math."
---

## Codex adapter note

This skill is generated from `skills/capital-allocation.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# Capital Allocation Scorecard & Owner Earnings Audit: Buffett's True Economic Lens

Execute a forensic 5–10 year Capital Allocation & Owner Earnings Audit on `$ARGUMENTS` to answer:

> How much true Owner Earnings does this business actually produce, where did every dollar of cash go over the past 5–10 years, did management create more than \$1 of earning-power value for every \$1 retained, and does today's price pass Buffett's simple napkin-math test without needing DCF heroics?

> "Owner earnings represent (a) reported earnings plus (b) depreciation, depletion, amortization, and certain other non-cash charges ... less (c) the average annual amount of capitalized expenditures for plant and equipment, etc. that the business requires to fully maintain its long-term competitive position and its unit volume." — Warren Buffett (1986 Berkshire Hathaway Shareholder Letter)
>
> "Unrestricted earnings should be retained only when there is a reasonable prospect—backed preferably by historical evidence or, when appropriate, by a thoughtful analysis of the future—that for every dollar retained by the corporation, at least one dollar of market value will be created for owners." — Warren Buffett (1984 Berkshire Hathaway Shareholder Letter)
>
> "After ten years on the job, a CEO whose company annually retains earnings equal to 10% of net worth will have been responsible for the deployment of more than 60% of all the capital at work in the business." — Warren Buffett (1987 Berkshire Hathaway Shareholder Letter)

*This workflow is for learning and investment research, not personalized investment advice.*

---

## Design Philosophy & Relationship to Existing Skills

Standard AI stock analysis focuses on headline EPS, P/E multiples, and 3-year target prices. Warren Buffett focuses on **Owner Earnings**, **Incremental Returns on Capital**, and **how management deploys every retained dollar**—and insists that truly compelling investments should look obvious on napkin math (*"you don't need to know a man's exact weight to know he's fat"*).

This skill is a standalone experimental module designed to test alongside existing `ai-berkshire` workflows without modifying them:

| Analytical Need | Existing / Companion Workflow |
|---|---|
| Broad 4-master company research | `/investment-research` or `/investment-team` |
| **5–10Y capital waterfall, Owner Earnings, $1 Test, ROIIC & buyback audit** | **`/capital-allocation` (this skill)** |
| Proxy KPI wiring, value-chain incentives & Lollapalooza | `/incentive-audit` |
| Single-period primary-source financial statement deep read | `/earnings-review` |
| 10-year terminal-value discount-rate stress test | `tools/terminal_value.py` (optional cross-check) |
| Financial data sourcing & two-source reconciliation rules | `skills/financial-data.md` |
| Portfolio opportunity-cost & sizing review | `/portfolio-review` |

---

## Input Format

```text
/capital-allocation "<company or ticker>" [window=10y|5y] [hurdle=0.10] [currency=USD|HKD|CNY|TWD|...]
```

- **Company or ticker** is required (Chinese, English, or ticker symbol).
- **Window**: Default `10y` when listed >=10 years; minimum `5y` full fiscal years when available (shorter windows must be explicitly justified and trigger an audit warning).
- **Target hurdle (`r`)**: Same currency as cash flows. Default `10%` (`0.10`) for USD/HKD, `8%` (`0.08`) for CNY (matching `tools/terminal_value.py` currency bands).
- **Report language**: Write the final report in the language of the user's request (English if invoked in English; Chinese if invoked in Chinese).

---

## Core Research Discipline (Mandatory)

1. **Confirm today's date first**: Run `date` before starting research. State the exact data cutoff date, latest audited fiscal year, latest interim filing, and market-price reference date in the report header.
2. **Primary-source financial data & two-source cross-validation**: Strictly follow `skills/financial-data.md` (US: SEC EDGAR 10-K + Macrotrends/StockAnalysis; HK: HKEXnews + AAStocks/Macrotrends; A-share: CNINFO + Eastmoney; TW: `tools/twstock_data.py` + MOPS/Goodinfo). Flag any >1% discrepancy across sources and resolve to audited annual reports.
3. **Single currency & consistent units**: Retain the company's native reporting currency; never mix currencies in one table; state FX rate and ADR conversion ratio explicitly whenever converting. Use split-adjusted prices for multi-year per-share tests.
4. **Exact Decimal arithmetic only — zero mental math**:
   - Baseline market cap, valuation ratios, and cross-source checks → `python3 tools/financial_rigor.py`
   - Owner Earnings, Waterfall, $1 Test + ROIIC, Buyback Audit, and Pre-Release Gate → `python3 tools/capital_allocation.py`
   - Embed verbatim tool outputs in the report appendix so every number is auditable.
5. **Accounting anti-illusion rules**:
   - **SBC Integrity**: Never ignore SBC in OCF-based FCF/Owner Earnings, and NEVER double-subtract SBC from GAAP Net Income (which already deducts SBC). Always reconcile Method A (from GAAP NI) against Method B (from OCF minus SBC).
   - **Excess vs. Operating Cash**: Never blindly subtract restricted cash, customer float, or minimum operating cash from Market Cap to flatter EV (`evals/rubrics/core.json` `R-D03`). Verify cash split in balance-sheet footnotes.
   - **Cycle Smoothing**: For cyclical businesses, avoid single-year peak/trough endpoints when computing ROIIC or $1 Test; disclose 3-year start/end averages when relevant.
6. **Epistemic labeling & quote discipline**: Separate **Verified fact**, **Estimate** (especially Maintenance CapEx), **Assumption**, and **Analytical judgment**. Never invent Buffett/Munger quotes.
7. **Offline / search failure guard**: If live web search is blocked/unavailable, stop and state prominently that live primary filings cannot be verified—never fabricate 5–10 year financial histories from training memory.

---

## Execution Workflow

### Step 0: Archetype Routing & Data Quality Rating (Mandatory)

Before pulling numbers, classify the business into its **Capital Allocation Archetype** so formulas are never misapplied:

| Archetype | Applicable Lens | Required Adjustments |
|---|---|---|
| **1. Standard Operating / Asset-Light Compounder** | Full `tools/capital_allocation.py` pipeline (Owner Earnings, Waterfall, $1 Test, ROIIC, Buyback Audit) | Watch SBC distortion & capitalized software/R&D |
| **2. Capital-Intensive / Manufacturing / Infrastructure** | Full pipeline with heightened focus on **Maintenance vs. Growth CapEx** and **cycle-adjusted ROIIC** | Check useful-life accounting changes, replacement cost, and debt maturity schedule |
| **3. Negative Working Capital / Ultra-Asset-Light** (e.g., Apple, Costco, See's, SaaS leaders) | Full pipeline, but **do not force raw ROIIC** when `ΔInvested Capital <= 0` | Tool flags `CAPITAL-FREE GROWTH`; evaluate via Cash Conversion, Per-Share Owner Earnings CAGR, and Buyback/Dividend deployment |
| **4. Financial / Insurance / Bank** | Standard CapEx/NWC Owner Earnings & EV/Invested Capital **do NOT apply** | Use `--financial-archetype` in `audit`; evaluate **Regulatory Capital Generation**, **BVPS + Dividends CAGR**, **ROE / ROTCE**, **Cost of Float & Combined Ratio** (insurers), **CET1 & Net Charge-Offs** (banks), and **Buyback vs. Tangible Book Value** |

Rate **Historical Data Quality**:
- **Grade A**: 5–10 years of audited annual reports + clear CapEx / share-repurchase footnote detail.
- **Grade B**: 5+ years of financials, but Maintenance vs. Growth CapEx or yearly average buyback prices must be estimated (label every estimate and run sensitivity).
- **Grade C**: <5 full fiscal years or opaque cash-flow/footnote disclosure → lower confidence; trigger `INSUFFICIENT HISTORY` if multi-year allocation patterns cannot be verified honestly.

---

### Step 1: Parallel Multi-Year Primary Data Collection & Baseline Checks

Collect the 5–10 year dataset (using parallel background agents when available: Track A = 5–10Y Income/Cash-Flow/Balance-Sheet tables; Track B = Share-repurchase footnotes, SBC footnotes, CapEx disclosures & M&A history; Track C = Current market pricing, peer/risk-free rates & independent second-source verification):

1. **Annual Series (5–10 Full Fiscal Years + Latest TTM)**:
   - Revenue, Operating Income (EBIT), Effective Tax Rate, NOPAT (`EBIT × (1 - effective_tax_rate)`), GAAP Net Income, D&A, SBC.
   - Operating Cash Flow (OCF), Total CapEx, Net Cash Acquisitions (M&A), Gross Share Repurchases ($ spent AND shares retired from equity footnote), Cash Dividends Paid, Debt Issued / Repaid, Equity Issued, Asset Sales.
   - Year-end Cash & Marketable Securities (distinguishing **Restricted / Operating Cash** vs. **Truly Excess Cash**), Total Debt (incl. leases consistently), Shareholders' Equity, Invested Capital (`Total Debt + Equity - Excess Cash` or Operating Assets - Non-Interest-Bearing Current Liabilities — state exact formula and keep consistent across start & end!).
   - Diluted Shares Outstanding (start & end of each year), Split-Adjusted Share Price, Annual Average P/E (for buyback timing audit).
2. **Baseline Verification via `tools/financial_rigor.py`**:
```bash
python3 tools/financial_rigor.py verify-market-cap \
  --price {price} --shares {diluted_shares} --reported {reported_mcap} --currency {currency}

python3 tools/financial_rigor.py cross-validate \
  --field "{metric}" --values '{"10-K/Annual Report": v1, "Secondary Source": v2}' --unit "{unit}"

python3 tools/financial_rigor.py verify-valuation \
  --price {price} --eps {eps} --bvps {bvps} --fcf-per-share {fcf_ps} --dividend {dps}
```

---

### Step 2: Forensic Maintenance vs. Growth CapEx Derivation (No Hand-Waving)

For non-financial companies, explicitly triangulate **Maintenance CapEx** using at least **2 independent methods** before running the Owner Earnings tool:

1. **Primary Disclosure Method (Priority 1)**: Management's explicit Maintenance vs. Growth CapEx breakdown in 10-K / MD&A / Investor Day (label **Verified fact** if directly disclosed).
2. **Greenwald Historical PPE/Sales Method**:
   - Compute 5–10Y median `Gross (or Net) PPE / Revenue`.
   - `Growth CapEx ≈ (PPE / Revenue) × ΔRevenue` (0 if revenue declined).
   - `Maintenance CapEx = Total CapEx - Growth CapEx` (clamped to `[0, Total CapEx]`).
3. **Inflation-Adjusted D&A Benchmark**:
   - Compare against GAAP D&A (excluding acquired intangible amortization).
   - **AI / Tech CapEx Trap Check**: If the company recently surged server/GPU/data-center CapEx or extended depreciation useful lives (e.g., from 3–4 years to 5–6 years), GAAP D&A **understates** true economic replacement cost. Disclose any useful-life extension found in footnotes and err on the higher (more conservative) Maintenance CapEx estimate!

Document the range (Low / Base / High Maintenance CapEx) and pass the conservative Base estimate to `tools/capital_allocation.py`.

---

### Step 3: Exact Programmatic Calculation Pipeline (`tools/capital_allocation.py`)

Run **all 5 commands** (skipping only inapplicable pieces for Financial Archetype as noted in Step 0) and embed the verbatim outputs in the report appendix.

#### 3.1 Gate Check First — Discipline Audit (`audit`)
Run before finalizing numbers (and again on final report numbers in Step 6):
```bash
python3 tools/capital_allocation.py audit \
  --years {N} --currency {currency} \
  --maint-capex {maint_capex} --total-capex {total_capex} --da {da} \
  --sbc-mode both-reconciled --cash-split-verified
```
*(Add `--short-window-justified`, `--low-maint-justified`, or `--financial-archetype` ONLY when genuinely warranted and explicitly explained in the report.)*

#### 3.2 Module A — Buffett 1986 Owner Earnings & Napkin-Math Obviousness Test (`owner-earnings`)
```bash
python3 tools/capital_allocation.py owner-earnings \
  --net-income {gaap_ni} --da {da} --other-non-cash {other_nc_ex_sbc} \
  --maint-capex {maint_capex} --total-capex {total_capex} \
  --working-cap-drain {wc_drain} --ocf {ocf} --sbc {sbc} \
  --market-cap {mcap} --net-debt {debt_minus_excess_cash} \
  --rf {rf_10y} --hurdle {hurdle} --est-growth {conservative_g} \
  --currency {currency} --unit {unit}
```
Required interpretation in report:
- Reconcile **Method A (from GAAP NI)** vs. **Method B (from OCF minus SBC)**. If the gap exceeds 15%, identify the exact cash-flow bridge line item (working capital, deferred taxes, restructuring, non-operating gains).
- State the **Napkin-Math Obviousness Verdict**: Does Owner Earnings Yield + modest organic growth clear the hurdle *without* multiple expansion or 10-year DCF heroics?
- If the verdict is `SPREADSHEET REQUIRED`, explicitly ask Buffett's question: *"Are we buying an obvious margin of safety, or are we paying upfront for 10 years of flawless reinvestment?"*

#### 3.3 Module B — 5–10 Year Capital Allocation Waterfall (`waterfall`)
```bash
python3 tools/capital_allocation.py waterfall \
  --data '[{"year":2021,"ocf":...,"capex":...,"acquisitions":...,"buybacks":...,"dividends":...,"sbc":...,"debt_issued":...,"debt_repaid":...}]' \
  --cash-change {observed_net_cash_change} --currency {currency} --unit {unit}
```
Required interpretation in report:
- Show the complete dollar-for-dollar pie chart / table of **Sources** vs. **Uses** (and % of OCF).
- Contrast **Gross Shareholder Return** vs. **Net Shareholder Return (ex-SBC)**.
- Diagnose the capital allocation regime (Organic Compounder / Serial Acquirer / Cannibal / Capital-Intensive Reinvestor / Cash Hoarder / Diluter) and evaluate whether that regime fits the business's reinvestment runway.

#### 3.4 Module C — Buffett's 1984 \$1 Test & Incremental ROIC (`dollar-test`)
```bash
python3 tools/capital_allocation.py dollar-test \
  --years {N} --start-mcap {start_mcap} --end-mcap {end_mcap} \
  --cum-net-income {cum_ni} --cum-dividends {cum_div} \
  --cum-buybacks {cum_bb} --cum-sbc {cum_sbc} \
  --start-earnings {start_ni} --end-earnings {end_ni} \
  --start-price {adj_start_price} --end-price {end_price} --cum-retained-eps {cum_eps_minus_dps} \
  --start-invested-capital {start_ic} --end-invested-capital {end_ic} \
  --start-nopat {start_nopat} --end-nopat {end_nopat} --cum-nopat {cum_nopat} \
  --hurdle {hurdle} --currency {currency} --unit {unit}
```
Required interpretation in report:
- **Expose Multiple-Expansion Illusions**: Separate market-cap gain driven by **Fundamental Earnings Growth** vs. **P/E Re-Rating**. A company that only passes the classic \$1 Test because its P/E doubled from 15x to 30x did *not* pass Buffett's test on merit; conversely, a strong compounder whose P/E compressed from 30x to 15x should be credited on its **Multiple-Neutral \$1 Test** and **Per-Share \$1 Test**.
- **ROIIC Reality Check**: Compare **Stock ROIC** (legacy moat) vs. **Incremental ROIC (ROIIC)** (where new dollars are actually earning returns today!). If Stock ROIC is 40% but 5-year ROIIC dropped to 8%, the reinvestment runway is exhausting or management is diversifying into inferior businesses (*diworsification*).
- **Optional Cross-Check with `tools/terminal_value.py`**: If stress-testing a 10-year horizon, plug the *empirically measured ROIIC* (not guessed ROIC) into `tools/terminal_value.py pe / flip`—explicitly framing it as a stress test secondary to Owner Earnings math.

#### 3.5 Module D — Buyback Quality, SBC Absorption & Timing Audit (`buyback-audit`)
*(Unit rule: keep `buybacks`, `sbc`, and `market_cap` in the same currency unit, e.g., `$B`; if supplying `shares_repurchased`, keep it in matching scale—e.g., billions of shares when `buybacks` is in `$B`—or supply yearly `avg_price` and let the tool derive shares exactly.)*
```bash
python3 tools/capital_allocation.py buyback-audit \
  --data '[{"year":2021,"buybacks":...,"sbc":...,"shares_start":...,"shares_end":...,"avg_price":...,"avg_pe":...}]' \
  --current-price {current_price} --market-cap {mcap} --currency {currency} --unit {unit}
```
Required interpretation in report:
- **Real Share Count Reduction**: Did diluted share count actually shrink, or did buybacks merely mask SBC issuance?
- **Timing Discipline**: Compare **Spend-Weighted P/E** vs. **Simple-Average P/E** across the cycle. Did management act like Henry Singleton / Buffett (buying aggressively when cheap, pausing when expensive) or like typical corporate managers (buying heavily at peak multiples and freezing buybacks during drawdowns)?
- **Net Value Created / Destroyed**: Compare spend-weighted average repurchase price against current price and estimated intrinsic value.

#### 3.6 Module E — Forensic M&A & Major Capital-Project Post-Mortem
List the **top 3–5 acquisitions or major internal capital bets** over the past 5–10 years:

| Year | Target / Project | Cash / Stock Cost | Funding Mix | Subsequent Impairment / Write-Down? | Estimated Post-Deal Return vs. Hurdle | Honest Verdict (`Value-Creating` / `Mixed` / `Value-Destructive` / `Too Early`) |
|---|---|---:|---|---|---|---|

Also evaluate **Balance-Sheet & Distress Resilience**: Net Debt / Owner Earnings, weighted average debt maturity & fixed vs. floating rate mix, covenant/refinancing walls over the next 3–5 years, and whether idle cash hoarding is dragging down returns (or serving as deliberate crisis dry powder).

---

### Step 4: Five-Pillar Scorecard, Blocking Red Lines & Dual Verdict

#### 4.1 Blocking Red-Line Gates (Cannot Be Averaged Away)
Check each explicitly (`PASS` / `TRIGGERED` / `UNKNOWN`):
1. **Chronic Value Destruction Gate**: Heavy reinvestment (>40% of OCF) over >=5 years at ROIIC structurally below cost of capital with no credible pivot.
2. **Stealth Dilution Gate**: Spending material cash on "shareholder-friendly buybacks" while diluted share count stays flat/rises AND management promotes Non-GAAP ex-SBC earnings.
3. **Destructive Serial M&A / Balance-Sheet Fragility Gate**: Repeated goodwill write-downs, stock-financed acquisitions at depressed multiples, or refinancing vulnerability in a downturn.
4. **Earnings-to-Cash Breakdown Gate**: 5-year cumulative OCF materially below GAAP Net Income (<70%) without verifiable structural growth explanation.
5. **Insufficient History Gate**: Grade `C` (<5 years verifiable cash-flow history and insufficient primary disclosures).

#### 4.2 Five Capital Allocation Pillars (Integer 1–5 `★`, No Half Stars, No Composite Average)
| Pillar | Rating (1–5 `★`) | Hard Quantitative Evidence | Key Counter-Argument / Risk |
|---|:---:|---|---|
| 1. Organic Reinvestment & ROIIC | | | |
| 2. M&A Discipline | | | |
| 3. Share Repurchase Quality (Net of SBC & Timing) | | | |
| 4. Dividend & Balance-Sheet Hygiene | | | |
| 5. Owner Earnings Quality & Valuation Obviousness | | | |

#### 4.3 Dual Verdict (Separate Management Skill from Today's Price!)
Always output **both** verdicts clearly—because an elite capital allocator can still be overpriced, and a mediocre allocator can be dirt cheap:

1. **Capital Allocation Verdict** (choose exactly one):
   - `ELITE CAPITAL ALLOCATOR (OUTSIDER-GRADE)`
   - `DISCIPLINED ALLOCATOR`
   - `MIXED / REINVESTMENT UNPROVEN`
   - `VALUE-DILUTIVE ALLOCATOR`
   - `CAPITAL DESTROYER / DISQUALIFIED`
   - `INSUFFICIENT HISTORY`
2. **Valuation Obviousness Verdict** (from `owner-earnings` napkin math, choose exactly one):
   - `FAT PITCH (PASSES NAPKIN MATH)`
   - `FAIR (REQUIRES REINVESTMENT EXECUTION)`
   - `SPREADSHEET REQUIRED (NO OBVIOUS MARGIN OF SAFETY)`
   - `NEGATIVE / UNVERIFIABLE OWNER EARNINGS`

#### 4.4 Both-Sides Stress Test & Falsification Triggers
- **Why Past ROIIC / Allocation Could Fail Going Forward**: Reinvestment runway saturation, law of large numbers, AI/capex cycle overhang, CEO succession risk.
- **Why Recent Weak Metrics Could Be Temporary**: Front-loaded growth CapEx not yet monetized, temporary cyclical trough, new management pivoting capital allocation.
- **3–5 Concrete Falsification Triggers**: Exact measurable thresholds (e.g., 3-year rolling ROIIC < hurdle, SBC/Buyback ratio > 60%, debt-funded buybacks at >25x Owner Earnings, Maintenance CapEx creeping above X% of sales).

---

### Step 5: Required Report Structure & Save Location

Save the completed report to:
`reports/{company}/{company}-capital-allocation-{YYYYMMDD}.md`

Use these clear sections in order:
1. **Header & Dual Executive Verdict** (Data cutoff date, latest audited/interim filings, currency/unit, Archetype, Data Quality Grade A/B/C, Capital Allocation Verdict + Valuation Obviousness Verdict, Blocking Gates, Five-Pillar Scorecard)
2. **Archetype, Data Quality & Accounting Methodological Notes** (SBC treatment, Excess vs. Operating Cash split, Maintenance vs. Growth CapEx derivation & sensitivity range)
3. **Buffett Owner Earnings & Napkin-Math Valuation Test** (Method A vs. Method B reconciliation table + Hurdle & Implied Growth analysis)
4. **5–10 Year Capital Allocation Waterfall** (Full annual & cumulative Sources/Uses table + Gross vs. Net-of-SBC Shareholder Return + Allocation Regime)
5. **Buffett's \$1 Test & Incremental ROIC (ROIIC)** (Classic, Operating-Retained, Per-Share, and Multiple-Neutral \$1 Tests + P/E Expansion Decomposition + Stock ROIC vs. ROIIC)
6. **Buyback Quality, SBC Absorption & Timing Audit** (Yearly buybacks vs. SBC, real share count CAGR, Spend-Weighted P/E vs. Simple-Average P/E, Value Created/Destroyed)
7. **M&A Post-Mortem & Balance-Sheet Resilience**
8. **Steelman Counter-Arguments & Falsification Triggers**
9. **Appendix: Exact Calculation & Audit Log** (Verbatim `tools/financial_rigor.py` and `tools/capital_allocation.py` outputs + Primary/Secondary Source Register)

---

### Step 6: Mandatory Two-Gate Release Audit

Before treating the report as final, **both** gates must pass:

**Gate 1 — Data Spot-Check (`tools/report_audit.py`):**
```bash
python3 tools/report_audit.py extract \
  --report reports/{company}/{company}-capital-allocation-{YYYYMMDD}.md

# Re-verify every extracted figure against primary filings / skills/financial-data.md sources, then:
python3 tools/report_audit.py verdict \
  --results '<verified JSON>' \
  --report {company}-capital-allocation-{YYYYMMDD}.md
```

**Gate 2 — Final Capital-Allocation Discipline Re-Audit (`tools/capital_allocation.py audit`):**
Re-run `audit` using the **exact final parameters written into the report** (since numbers often shift during drafting):
```bash
python3 tools/capital_allocation.py audit \
  --years {final_years} --currency {currency} \
  --maint-capex {final_maint_capex} --total-capex {final_total_capex} --da {final_da} \
  --sbc-mode {final_sbc_mode} --cash-split-verified
```

- Both gates must return **【准出 / PASS】** (exit code 0). If either rejects, fix the report and re-run both gates until clean.

---

## Key Principles

- **Capital allocation is the CEO's ultimate exam**: Generating cash is half the job; deploying it over a decade determines per-share compounding.
- **SBC is a real expense, never a free cash flow boost**: Reconcile GAAP NI and OCF ex-SBC every single time.
- **Never confuse a P/E bubble with capital-allocation skill**: Always decompose the \$1 Test into earnings growth vs. multiple shift.
- **Buybacks create value only below intrinsic value**: Buying high to offset SBC is cash leakage, not shareholder friendliness.
- **Napkin math beats spreadsheet heroics**: If a thesis needs a 10-year terminal-multiple stretch just to clear a 10% hurdle, label it honestly as `SPREADSHEET REQUIRED`.
