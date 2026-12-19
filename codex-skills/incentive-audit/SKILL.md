---
name: incentive-audit
description: "Munger Incentives, Mental Models & Lollapalooza Audit: forensic dissection of executive proxy/remuneration contracts, value-chain stakeholder incentives, multi-force Lollapalooza stacks (positive & reverse), and cognitive bias traps."
---

## Codex adapter note

This skill is generated from `skills/incentive-audit.md` so Claude Code and Codex users share one canonical workflow.

- Treat `$ARGUMENTS` as the user's request in the current Codex thread.
- When the source mentions Claude-only surfaces such as Task, Agent, WebSearch, Bash, Read, or Write, use the closest Codex capability available in this session: subagents when available, web search when needed, shell commands for local tools, and normal file edits for workspace files.
- If the source uses Claude Code team orchestration (TeamCreate, TaskCreate, TaskUpdate, SendMessage, TeamDelete) and this client has no equivalent, run each role as an independent parallel subagent (or sequentially if subagents are unavailable), collect each role's full report directly, and skip team creation, messaging, shutdown and cleanup steps. Keep every role's research requirements unchanged.
- Use shared project tools from `tools/` in this repository. Prefer running commands from the repository root with paths like `python3 tools/financial_rigor.py ...`; if the current thread starts outside the repo, locate the actual checkout path first instead of assuming a fixed home-directory path.
- Before starting research, run the `date` command to confirm today's date; treat it as the baseline for "latest" data and state the data cutoff date in the report header. Never assume the current date from training data.
- Preserve the research quality rules from `AGENTS.md`: cross-check financial data, use exact arithmetic tools for valuation/math, and clearly label uncertainty and source gaps.

# Incentive & Lollapalooza Audit: Charlie Munger's Behavioral Operating System

Execute a forensic Munger-style Incentive, Mental-Models, and Lollapalooza Audit on `$ARGUMENTS` to answer:

> How is every actor in and around this business actually rewarded, where do those incentives align with or quietly sabotage long-term minority owners, which independent forces are compounding together (positively or negatively), and what cognitive biases could fool an investor analyzing this stock?

> "Show me the incentive and I'll show you the outcome." — Charlie Munger (Berkshire Hathaway Annual Meetings / *Poor Charlie's Almanack*)
>
> "I think I've been in the top 5% of my age cohort all my life in understanding the power of incentives, and all my life I've underestimated it." — Charlie Munger (*The Psychology of Human Misjudgment*, 1995/2005)

*This workflow is for learning and investment research, not personalized investment advice.*

---

## Design Philosophy & Relationship to Existing Skills

Most investment research treats Charlie Munger as a generic "bear-case checklist." In reality, Munger's two sharpest analytical weapons were **(1) relentless forensic attention to human incentives**—not what people *say* their mission is, but what their contracts and environment *pay* them to do—and **(2) a multidisciplinary latticework of mental models**, culminating in the **Lollapalooza effect** (when 3 or more independent forces reinforce each other non-linearly).

This skill is a standalone experimental module designed to test alongside existing `ai-berkshire` workflows without modifying them:

| Analytical Need | Existing / Companion Workflow |
|---|---|
| Broad 4-master company research | `/investment-research` or `/investment-team` |
| CEO biography, strategic track record & integrity history | `/management-deep-dive` |
| **Exact compensation KPI wiring, value-chain incentives, Lollapalooza & bias audit** | **`/incentive-audit` (this skill)** |
| 5–10Y capital deployment waterfall, Owner Earnings, $1 Test & ROIIC | `/capital-allocation` |
| Financial data sourcing & two-source reconciliation rules | `skills/financial-data.md` |
| Pre-purchase screening & mirror test | `/investment-checklist` |
| Post-purchase monitoring | `/thesis-tracker` |

**How `/incentive-audit` differs from `/management-deep-dive`:** `/management-deep-dive` asks *"Is this CEO honest and capable?"* `/incentive-audit` asks *"Even if the CEO changes tomorrow, what behaviors does the **structural incentive architecture**—proxy formulas, sales commissions, dealer economics, customer lock-in, Wall Street expectations, and governance voting rights—inevitably produce?"*

---

## Input Format

```text
/incentive-audit "<company or ticker>" [focus=full|proxy|value-chain|lollapalooza] [holding=none|watching|existing] [thesis_file=...]
```

- **Company or ticker** is required (Chinese, English, or ticker symbol).
- Optional `holding` (`none` / `watching` / `existing`) calibrates the **Investor Cognitive Bias Audit** in Step 3.5 (e.g., testing Commitment/Consistency and Endowment Bias if you already own the stock).
- **Report language**: Write the final report in the language of the user's request (English if invoked in English; Chinese if invoked in Chinese).

---

## Core Research Discipline (Mandatory)

1. **Confirm today's date first**: Run `date` before starting research and record the exact data cutoff date plus latest proxy/annual filing dates in the report header. Never assume dates from training memory.
2. **Primary filings over commentary**: Read the actual compensation and governance disclosures first:
   - **US equities**: SEC EDGAR `DEF 14A` (Proxy Statement — CD&A, Summary Compensation Table, Grants of Plan-Based Awards, Pay-versus-Performance, Security Ownership), `Form 10-K` (Item 1A Risk Factors, Item 13 Certain Relationships, SBC footnote), `Form 4` (insider transactions), `20-F` Item 6 (foreign private issuers).
   - **HK equities**: HKEXnews Annual Report (Directors' Emoluments, Share Option / Share Award Schemes, Connected Transactions, Corporate Governance Report) + HKEX Disclosure of Interests (SDI).
   - **A-shares**: CNINFO / Eastmoney Annual Report (Section on Directors/Supervisors/Senior Management Remuneration, Equity Incentive Plan drafts — 股权激励计划考核指标, Related-Party Transactions).
   - **Taiwan equities**: MOPS (Annual Report & Remuneration Committee disclosures) + `tools/twstock_data.py`.
3. **Cross-verify quantitative figures**: Follow `skills/financial-data.md`. Key financial, share-count, SBC, and market-cap numbers must be verified across >=2 independent sources (flag discrepancies >1% and resolve against primary filings). Keep a single reporting currency per table.
4. **Exact arithmetic only**: Use `python3 tools/financial_rigor.py` (`verify-market-cap`, `cross-validate`, `calc`) for all pay ratios, economic vs. voting stakes, SBC-to-OCF ratios, and dilution calculations. Never perform mental arithmetic.
5. **Epistemic labeling**: Explicitly label material statements as **Verified fact**, **Estimate**, **Assumption**, or **Analytical judgment**. Never present speculation about unwritten internal incentives as fact.
6. **Strict quote & anti-fabrication discipline**: Never invent quotes from Munger, Buffett, or executives. Any quoted master commentary or management promise must cite a verifiable primary source (filing/page/date or published speech/letter). If a company does not disclose exact bonus KPI weights, write `Not disclosed` and treat the opacity itself as an analytical finding.
7. **Offline / search failure guard**: If live web search is unavailable or blocked, **stop and disclose prominently** (`⚠️ Live web search unavailable; cannot audit current proxy filings`). Never fabricate current proxy compensation tables from training memory.

---

## Execution Workflow

### Step 0: Disclosure Quality & AI Bias Pre-Audit (Mandatory)

Before launching investigation tracks, rate the company's **Governance & Incentive Disclosure Richness**:

| Grade | Characteristics | Primary AI Trap | Required Counter-Strategy |
|---|---|---|---|
| **A (Full Proxy Transparency)** | US `DEF 14A` or detailed annual remuneration report with exact KPI formulas, target/threshold/max tables, peer group, and Form 4 trail | Being seduced by polished CD&A PR ("pay for performance!") while missing adjusted-metric loopholes, lowered targets, or peer-group ratcheting | Audit the *gap* between GAAP reality and bonus-adjusted KPIs; check 3-year target changes and real share dilution |
| **B (Partial Disclosure)** | HKEX / A-share / `20-F` foreign issuer reporting aggregate pay bands, equity incentive vesting thresholds, or limited CEO KPI detail | Filling missing bonus weights with plausible-sounding assumptions ("likely tied to revenue and profit") | Explicitly mark undisclosed KPIs as `Not disclosed`; lean heavier on revealed behavior (historical capital allocation, insider buying/selling, equity plan vesting rules, value-chain evidence) |
| **C (Opaque / Controlled / Private)** | Minimal remuneration disclosure, VIE / complex holding structures, related-party ecosystems, or newly listed | Treating lack of public complaints as "aligned" OR automatically condemning without first-principles structural analysis | Apply first-principles incentive deduction from ownership structure and cash flows; downgrade confidence; trigger `INSUFFICIENT DISCLOSURE` if core agency questions cannot be verified |

State the Grade (A/B/C) and specific disclosure gaps at the top of the report.

---

### Step 1: Parallel Primary-Source Investigation (4 Independent Tracks)

Launch **4 independent parallel research agents** (via the Claude Code `Agent` tool, with web search and shell tools, all launched in the same turn) so no single context window anchors the whole audit:

#### Track 1: Executive & Board Compensation Architect (`proxy-architect`)
Research and extract from the latest 2–3 years of Proxy Statements / Annual Reports:
1. **Exact Pay Structure (CEO, CFO, Key NEOs)**: Base salary, Short-Term Incentive (STI / annual cash bonus), Long-Term Incentive (LTI: split strictly into time-vested RSUs vs. performance-vested PSUs vs. stock options), and perquisites.
2. **Exact KPI Formulas & Weights**: Every financial/operational metric driving STI and LTI (e.g., Adjusted EBITDA, Revenue, Non-GAAP EPS, ROIC, Relative TSR, FCF per share), including threshold/target/maximum payout curves and *what items management excludes* in "Adjusted" definitions (especially whether SBC, restructuring, or M&A amortization are excluded!).
3. **Gaming & Goalpost-Moving Check (3-Year Trail)**: Did the Compensation Committee lower targets mid-cycle, swap out a missed metric for an easier one, grant "special one-time retention awards" after poor performance, or cherry-pick a larger/higher-paying peer group to ratchet pay up?
4. **Skin in the Game & Governance Symmetry**:
   - Beneficial ownership: exact **economic ownership %** vs. **voting power %** (dual-class shares, super-voting founders, golden shares, VIE control).
   - **Munger Pay-vs-Wealth Ratio**: `Value of CEO's Directly Owned Unencumbered Shares / Annual Total Compensation` (does the CEO build wealth by compounding per-share value alongside owners, or by harvesting annual paychecks and selling vested RSUs?).
   - 3-year insider transaction history: open-market discretionary purchases vs. 10b5-1 scheduled sales vs. discretionary dumps; share pledging or hedging policies.
   - Board independence & incentives: director tenure, director stock ownership guidelines, staggered board, clawback policy, change-in-control / golden parachute triggers (single-trigger vs. double-trigger).

#### Track 2: Value-Chain Stakeholder Incentive Mapper (`value-chain-mapper`)
Map how **every non-executive actor** in the business ecosystem gets rewarded—and where perverse incentives hide:
1. **Front-Line Employees & Sales Force**: Quota structure, commission design (bookings vs. collected cash vs. customer retention), promotion criteria, engineering vs. finance culture, employee equity/SBC breadth, public employee feedback (Glassdoor / Blind / industry forums — labeled secondary).
2. **Distributors, Dealers, Franchisees & Channel Partners**: Volume rebates, channel-stuffing pressure, inventory financing, take-rate/commission tension, franchisee unit economics (are partners thriving or being squeezed?).
3. **Suppliers & Ecosystem Partners**: Pricing power abuse vs. shared-efficiency partnership (compare Costco/Walmart supplier discipline vs. predatory squeezing that degrades quality).
4. **Customers & End-Users**: Value-to-price ratio, hidden fees / dark patterns / lock-in resentment vs. genuine habit and delight, switching-cost fairness (do customers stay because they *love* it or because they are *trapped*?).
5. **External Gatekeepers (Auditors, Regulators, Wall Street)**: Auditor tenure & non-audit fees, regulatory capture or hostility, sell-side consensus pressure driving quarterly guidance games.
6. **Empirical Perverse-Behavior Scan**: Search regulatory enforcement actions, class-action lawsuits, whistleblower reports, FTC/SEC/SAMR/CFPB inquiries, product recalls, or customer-churn spikes that reveal incentive misfires in action.

#### Track 3: Lollapalooza & Multidisciplinary Mental-Models Analyst (`lollapalooza-analyst`)
Apply Munger's latticework of mental models (beyond standard finance/MBA checklists):
1. **Positive Lollapalooza Identification**: Test whether **3 or more distinct, independent forces** reinforce each other non-linearly. Explicitly verify each force's mechanism across disciplines:
   - *Economics / Scale*: Scale Economies Shared (Nick Sleep / Costco model), network effects, switching costs, float/negative working capital.
   - *Psychology*: Pavlovian habit/association, social proof, trust/brand halo, scarcity/treasure-hunt reward loop, reciprocity.
   - *Engineering / Physics*: Critical mass / breakpoint thresholds, redundancy & backup systems, friction minimization.
   - *Biology / Ecosystems*: Symbiosis vs. parasitism, niche dominance, evolutionary adaptability to regime shifts.
   - **Strict Anti-Hype Rule**: A single moat (e.g., "strong brand") or two correlated metrics ("high margin + high ROE") is **NOT** a Lollapalooza. Require >=3 genuinely independent reinforcing mechanisms with concrete empirical proof; if fewer than 3 exist, explicitly state `No Positive Lollapalooza Identified`.
2. **Reverse Lollapalooza (Failure Cascade / Inversion)**: Identify the 3+ forces that could combine simultaneously to cause severe permanent capital loss (e.g., leverage + pro-cyclical executive bonuses + technological disruption + customer resentment).
3. **Historical Base-Rate Analogies**: Find 2–3 historical companies with comparable incentive + business-model wiring (at least one winner and one blow-up/fader, e.g., Costco vs. Wells Fargo / Valeant / Boeing / GE) and extract the exact structural parallel.

#### Track 4: Accounting-Incentive Bridge & Investor Bias Auditor (`bias-auditor`)
1. **Where Bad Incentives Leak Into Financial Statements**:
   - Check whether Non-GAAP adjustments mirror executive bonus exclusions.
   - Check SBC as % of Revenue and % of OCF, net share dilution, capitalization of R&D/software, useful-life extensions, revenue recognition timing (channel stuffing / pull-forward), and M&A goodwill build-up (empire-building bias).
   - Check alignment with `/capital-allocation` if a prior report exists in `reports/{company}/`.
2. **Munger's 25 Psychological Tendencies — Dual-Side Audit**:
   - **Inside Management / Board**: Identify the top 3–5 active tendencies (e.g., *Incentive-Caused Bias*, *Commitment & Consistency Bias* on legacy bets, *Social Proof / Institutional Imperative* in CapEx/AI/M&A waves, *Envy / Peer-Group Pay Ratcheting*, *Deprival Superreaction* when defending a shrinking cash cow).
   - **Inside the Investor Analyzing This Stock**: Audit the exact traps facing a value investor right now:
     - *Authority / Social Proof Halo*: Do famous value investors (Buffett, Munger, Li Lu, Duan Yongping, Terry Smith, etc.) own it? **Mandatory Counterfactual**: *"If every famous 13F holder exited tomorrow, which facts alone would still support owning this business?"*
     - *Liking / Loving Bias*: Is product admiration blinding us to governance or valuation flaws?
     - *Availability / Narrative Whiplash*: Is a loud recent headline dominating base rates?
     - *Commitment / Endowment Bias* (especially if `holding=existing`): Would you buy this exact governance and incentive setup today with fresh cash?

---

### Step 2: Exact Programmatic Verification (Zero Mental Math)

After collecting data from all 4 tracks, run `tools/financial_rigor.py` for every ratio used in the report and preserve verbatim outputs for the appendix:

```bash
# 1. Verify market cap (price x diluted shares vs reported market cap)
python3 tools/financial_rigor.py verify-market-cap \
  --price {price} --shares {shares} --reported {reported_mcap} --currency {currency}

# 2. Cross-validate key figures across >=2 sources (e.g., SBC, OCF, Net Income, CEO Pay)
python3 tools/financial_rigor.py cross-validate \
  --field "{field_name}" --values '{"Primary Filing": val1, "Secondary Source": val2}' --unit "{unit}"

# 3. Exact ratios via Decimal calculator (examples)
#    - CEO Wealth-to-Annual-Pay Ratio = CEO_Unencumbered_Equity_Value / CEO_Total_Annual_Comp
#    - SBC / OCF % and SBC / Revenue %
#    - Voting-to-Economic Wedge = Voting_Pct / Economic_Pct
#    - CEO Pay / Net Income %
python3 tools/financial_rigor.py calc --expr '{exact_expression}'
```

If any cross-validation flags >1% variance, investigate and reconcile against the primary filing before drawing conclusions.

---

### Step 3: Synthesis — Required Analytical Matrices

Synthesize all 4 tracks into the following structured tables (no hand-waving, no skipping):

#### 3.1 Executive Compensation KPI Alignment Matrix
| Pay Component | Metric / KPI | Weight | Horizon | GAAP or Adjusted? | How It Can Be Gamed | Alignment Grade (`Aligned` / `Mixed` / `Gameable` / `Perverse`) | Evidence / Source |
|---|---|---:|---|---|---|---|---|

#### 3.2 Skin in the Game & Governance Symmetry Table
| Metric | Value | Benchmark / Munger Standard | Assessment | Source |
|---|---:|---|---|---|
| CEO Economic Ownership (%) | | Higher = stronger owner alignment | | |
| CEO / Insider Voting Power (%) | | Wedge > 2x = governance risk | | |
| CEO Unencumbered Equity / Annual Pay | | >10x = true owner; <3x = hired hand | | |
| LTI Performance-Based Share (PSU %) | | >50% tied to per-share ROIC/FCF | | |
| 3-Year Net Insider Open-Market Buys / Sells | | Discretionary buys > sales | | |
| SBC as % of Revenue / % of OCF | | Low & declining; not excluded from bonuses | | |
| Share Pledging / Hedging Allowed? | | Strictly prohibited | | |

#### 3.3 Six-Stakeholder Value-Chain Incentive Map
| Stakeholder | How They Are Rewarded | Alignment With Long-Term Owners | Perverse Incentive / Failure Mode | Verified Evidence (or `No Red Flags Found`) |
|---|---|---|---|---|
| Front-line employees & sales | | | | |
| Distributors / dealers / franchisees | | | | |
| Suppliers / ecosystem partners | | | | |
| Customers / end-users | | | | |
| Regulators / society | | | | |
| Auditors / Wall Street / debt holders | | | | |

#### 3.4 Lollapalooza Forces Analysis (Positive & Reverse)
- **Positive Lollapalooza Stack** (list each independent force, its discipline, its empirical proof, and *how* it multiplies the others—or explicitly state `No Positive Lollapalooza Identified`).
- **Reverse Lollapalooza Cascade** (explicit 3+ force chain that could trigger permanent capital impairment, plus early warning indicators).
- **Historical Analogies Table**: Company | Structural Parallel | Outcome | Key Lesson for This Target.

#### 3.5 Dual-Side Cognitive Bias Audit (Munger's Psychology of Human Misjudgment)
- **Table A — Active Biases Inside the Company**: Bias / Tendency | Concrete Behavioral Evidence | Financial / Strategic Cost | Mitigant (if any).
- **Table B — Active Biases Threatening the Investor**: Bias / Tendency | Specific Trap on This Stock | Mandatory Counterfactual / Debiasing Test.

---

### Step 4: Blocking Gates, Dimension Ratings & Explicit Verdict

#### 4.1 Blocking Red-Line Gates (Cannot Be Averaged Away)
Check every gate explicitly (`PASS` / `TRIGGERED` / `UNKNOWN`):
1. **Accounting / Metric Manipulation Gate**: Evidence of earnings/KPI manipulation driven by bonus thresholds or repeated bad-faith goalpost moving.
2. **Minority-Owner Expropriation Gate**: Tunneling, abusive related-party transactions, egregious dilution, or unchecked super-voting abuse.
3. **Systemic Perverse Ecosystem Gate**: Core revenue/profit depends on exploiting customers, franchisees, safety, or regulatory loopholes (Wells Fargo / Boeing / Valeant pattern).
4. **Disclosure Opacity Gate**: Grade `C` disclosure where critical executive incentives, related parties, or control rights cannot be verified from primary sources.

**Rule**: Any triggered Gate 1–3 overrides high scores elsewhere and forces `PERVERSE / DISQUALIFIED` (or `MISALIGNED / AGENCY RISK` if isolated and actively remediated with verifiable board action). Triggering Gate 4 forces `INSUFFICIENT DISCLOSURE`. Never average a failed gate away.

#### 4.2 Qualitative Dimension Scorecard (Integer 1–5 `★`, No Half Stars, No Composite Average)
| Dimension | Rating (1–5 `★`) | Core Evidence | Key Counter-Argument |
|---|:---:|---|---|
| Executive Incentive Alignment | | | |
| Skin in the Game & Governance Symmetry | | | |
| Value-Chain Stakeholder Alignment | | | |
| Lollapalooza Durability (Positive vs. Reverse) | | | |
| Investor Cognitive-Bias Safety | | | |

#### 4.3 Exactly One Classification Verdict
Select **exactly one**:
- `OWNER-ALIGNED LOLLAPALOOZA` — Rare alignment across proxy, ownership, and value chain + verified >=3-force positive Lollapalooza.
- `ALIGNED / SOUND INCENTIVES` — Clean owner-oriented incentives with no structural agency red flags (even without a full Lollapalooza stack).
- `MIXED / MONITOR INCENTIVE DRIFT` — Fundamentally workable, but specific KPI loopholes, SBC creep, or stakeholder frictions require active monitoring.
- `MISALIGNED / AGENCY RISK` — Incentives materially favor short-term optics, empire-building, or insiders over minority owners; demands steep governance discount or pass.
- `PERVERSE / DISQUALIFIED` — Blocking red line triggered; structural incentive system actively destroys long-term owner value.
- `INSUFFICIENT DISCLOSURE` — Primary filings are too opaque to verify incentive alignment honestly.

#### 4.4 Both-Sides Stress Test & Monitoring Triggers
- **Steelman Counter-Case**: Explicitly argue why this verdict could be *too harsh* (if negative/mixed) or *too lenient* (if positive).
- **Falsification & Proxy Monitoring Checklist (3–5 Concrete Triggers)**: Exact future filing events (e.g., next DEF 14A KPI swap, insider buying/selling threshold, SBC/OCF breach, distributor churn) that would upgrade or downgrade the verdict.

---

### Step 5: Required Report Structure & Save Location

Save the completed report to:
`reports/{company}/{company}-incentives-{YYYYMMDD}.md`

Use these clear sections in order:
1. **Header & Executive Verdict** (Data cutoff date, latest proxy/annual filing dates, Disclosure Grade A/B/C, One-Paragraph Verdict, Blocking Gates Summary, Dimension Scorecard)
2. **Disclosure Quality, Scope & Epistemic Limitations**
3. **Executive Compensation & Proxy Contract Dissection** (Pay mix, KPI Alignment Matrix, 3-Year Goalpost Audit)
4. **Skin in the Game, Voting Wedge & Insider Behavior**
5. **Value-Chain Stakeholder Incentive Map** (6 stakeholders + empirical gaming scan)
6. **Lollapalooza & Multidisciplinary Mental-Models Analysis** (Positive Stack, Reverse Cascade, Historical Analogies)
7. **Accounting-Incentive Leakages & Dual-Side Cognitive Bias Audit**
8. **Steelman Counter-Arguments, Falsification Criteria & Proxy Monitoring Plan**
9. **Appendix: Verification & Audit Log** (Verbatim `tools/financial_rigor.py` outputs + Primary/Secondary Source Register with dates and URLs)

---

### Step 6: Mandatory Release Audit Gate

After writing the report file, run the repository's standard data-audit pipeline before treating the report as final:

```bash
# Step 1: Extract 15% random sample of numeric claims
python3 tools/report_audit.py extract \
  --report reports/{company}/{company}-incentives-{YYYYMMDD}.md

# Step 2: Re-verify every extracted value against primary filings / skills/financial-data.md sources

# Step 3: Render PASS (【准出】) / REJECT (【打回】) verdict
python3 tools/report_audit.py verdict \
  --results '<verified JSON>' \
  --report {company}-incentives-{YYYYMMDD}.md
```

- **【准出 / PASS】**: All sampled numbers within <=1% tolerance → report ready.
- **【打回 / REJECT】**: Fix discrepant figures, re-run verification, and repeat audit until PASS. Never ignore a failed audit.

---

## Key Principles

- **Contracts beat mission statements**: Read the proxy KPI footnotes, not the CEO's values slide.
- **Perverse incentives eventually win**: A great business can survive a bad quarter, rarely a bad incentive structure left unchecked for a decade.
- **No fake Lollapalooza**: Only call it Lollapalooza when 3+ independent forces demonstrably multiply each other.
- **Audit yourself too**: Borrowed conviction from famous 13Fs is still a cognitive bias.
- **Label opacity honestly**: Undisclosed bonus formulas are a finding, never a blank to fill with guesses.
