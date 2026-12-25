---
title: "AI Full Value Chain Funnel Screen: 98 Companies to 3 (Dec 2026, English)"
date: 2026-12-19
type: 筛选
---

# AI Full Value Chain Funnel Screen: 98 Companies to 3 (Dec 2026)

> English translation of `reports/AI全产业链-funnel-20261219.md`. Figures, tables and conclusions are the same as in the Chinese original. Chinese amounts in 亿 (100 million) are shown here in billions (bn) and trillions (tn).

**Report date**: 2026-12-19
**Data cut-off**: prices are the 2026-12-18 close (Yahoo Finance, latest trading day in each market). Financials are from each company's latest filed statements (US companies mostly the quarter ending September or October 2026; NVIDIA uses the FY27Q3 10-Q filed late on 2026-12-09; China A-shares use Q3 2026 reports; Tencent uses its 2025 annual report plus key points from its Q3 2026 announcement).
**Scope**: the full AI value chain — compute chips, memory, foundry and equipment, networking and optics, servers, cloud and models, AI applications. Power and cooling infrastructure appear only in the Layer 1 candidate list and are not treated separately.
**Method**: four-layer funnel (full-market scan → 5 hard-metric screen → detailed analysis → four-master deep analysis of 3 finalists). The memory sub-industry also runs through a separate cyclical channel (Layer 6).
**Currency**: Layer 1 market caps are converted to **US dollars** (Yahoo Finance rates, 2026-12-18/19: TWD/USD 0.03024, KRW/USD 0.000742, JPY/USD 0.006192, EUR/USD 1.0669, CNY/USD 0.1494, HKD/USD 0.1276). Company sections use each company's reporting currency, marked each time.
**Main data sources**: SEC EDGAR (XBRL companyfacts, 10-Q/8-K), Yahoo Finance (prices, market caps, financial time series, consensus estimates), Eastmoney F10 and Tencent quotes (China A-shares, second source), company announcements and IR press releases, news reports (list in 5.6).
**Calculation tool**: `tools/financial_rigor.py` (exact decimal arithmetic; market caps, PEs and three-scenario valuations were checked with the tool).
**Data audit**: `tools/report_audit.py` sampled 30 data points at random; 30 passed (2026-12-19). See "Data audit record" at the end.

> Disclaimer: this report is the output of a research framework, not personal investment advice. The author is not a licensed investment adviser. "Suggested weights" describe a hypothetical AI theme portfolio.

> **Conflict of interest**: this report was written by Claude, an AI model developed by Anthropic. Anthropic (ANT.US) listed on 2026-11-19 and is one of the companies in the scan pool. Anthropic was treated with the same 5 hard metrics as every other company (result: fail) and received no other evaluation. Readers should know about this relationship.

---

## Summary: conclusions first

| Dimension | Conclusion |
|------|------|
| Industry stage | **Late expansion, with valuations cut first**. Capex is still accelerating (Alphabet 2026 guidance US$195-205 bn, Meta US$135-145 bn), but the Philadelphia Semiconductor Index is −30.3% from its 52-week high and the median stock in the 55-company pool is −39.7% from its high |
| Direct causes of the sell-off | OpenAI's annualized revenue at end-November was about US$50 bn, almost 20% below its internal target (WSJ); NVIDIA's CEO scandal, board investigation, material weakness in internal controls and late 10-Q; neocloud financing delays; Fed rate hikes |
| Funnel result | 98 candidates → 55 in the pool → 25 after the 5 hard metrics (★★★) → 17 after raising the moat bar to ★★★★ → 10 that pass all 5 → 3 finalists |
| 3 finalists | **TSMC (2330.TW / TSM) / Alphabet (GOOGL) / NVIDIA (NVDA)** |
| Rating | TSMC ★★★★ / Alphabet ★★★ / NVIDIA ★★★ |
| Illustrative weights | TSMC 50-60% (core), Alphabet 25-35% (satellite), NVIDIA 5-15% (option; build only 1/3 until the board investigation concludes) |
| Cyclical channel | Cyclical mode is on for the memory sub-industry. Micron, SK Hynix, Samsung and GigaDevice all fail on normalized PE (17-21×, limit 9.5×). **No finalist from the cyclical channel** |
| Key risks | A break in the financing chain behind AI capex (OpenAI, neoclouds); Taiwan Strait geopolitics; the outcome of the NVIDIA investigations and export-control penalties |

**The four most important data points**:

1. **NVIDIA is one of the cheapest leaders in the pool and also the leader with the highest governance risk**. TTM PE 15.0×, forward PE 8.5×, FY27Q3 revenue US$115.8 bn (+103% YoY). On the other hand, receivables rose from US$38.5 bn to US$81.0 bn in 9 months (+111%), the company disclosed a material weakness in internal control over financial reporting, and the board is investigating the CEO's relationship with a former Megaspeed executive who is accused of spying for China, and possible export-control violations.
2. **Alphabet's TTM PE of 14.8× is inflated**. Of TTM net income of US$235.7 bn, about US$130.7 bn is pre-tax non-operating gains (mainly fair-value changes on investments in H1 2026). Using operating income only, taxed at 17%, the core PE is about 26.7× (estimate). On 2027 consensus EPS of US$14.88, the forward PE is about 19×.
3. **TSMC's local-share PE of 21.8× is at the top of its 2022-2025 year-end PE range (11.7-24.1×)**. January-November 2026 revenue rose 45.3% YoY, and TTM free cash flow is NT$1,457.6 bn. The ADR trades at about a 10.5% premium to the Taiwan shares.
4. **Profits at China A-share AI hardware leaders are not turning into cash**. Zhongji Innolight's net income for the first three quarters of 2026 was RMB 22.2 bn (+212%), but operating cash flow was only 0.36× net income; Eoptolink 0.13×; Cambricon 0.06×. All three fail the cash-flow metric and were dropped in Layer 2.

---

## 0. Industry background (as of December 2026)

### 0.1 Demand: capex still accelerating, financing getting tight

| Indicator | Data | Source |
|------|------|------|
| Alphabet 2026 capex guidance | US$195-205 bn; 2027 to "increase significantly" | Alphabet Q3 2026 earnings call |
| Alphabet Q3 2026 free cash flow | Operating cash flow US$42.3 bn − capex US$51.4 bn = **−US$9.1 bn** | SEC XBRL; Alphabet Q3 press release |
| Meta 2026 capex guidance | US$135-145 bn | Meta Q3 2026 results |
| Microsoft FY27Q1 capex | US$45.2 bn; FY27Q2 expected above US$50 bn | Microsoft FY27Q1 results |
| Microsoft commercial RPO | US$677 bn, +73% YoY | Same |
| Google Cloud backlog | US$561 bn | Alphabet Q3 2026 earnings call |
| OpenAI annualized revenue (end-November) | About US$50 bn, almost 20% below its internal Q4 target; new funding round target cut from US$30 bn to US$20 bn | WSJ (as reported by TNW, City AM) |

**The data show** that the two demand lines are diverging. Hyperscaler orders and capex keep rising, but OpenAI, the largest single AI buyer, is growing below its own target and has cut its funding round. Microsoft's 10-Q discloses US$10.0 bn of revenue from OpenAI in one quarter and US$7.2 bn of receivables from OpenAI. A financing problem at one downstream company can travel up the chain: Microsoft/Oracle/CoreWeave → NVIDIA/Broadcom → TSMC.

### 0.2 Supply: memory supercycle + rise of custom chips

- **Memory**: Micron's FY26 (to 2026-09-03) net income was US$85.0 bn; FY27Q1 revenue was US$63.6 bn and net income US$47.2 bn in a single quarter (SEC XBRL). SK Hynix's TTM ROE is 92%. This is the highest profit level the memory industry has ever recorded.
- **Custom chips**: Broadcom's FY26Q4 AI semiconductor revenue was US$22.3 bn (+245% YoY), with custom accelerators (XPUs) about 75% of it. Its FY27 AI revenue target was raised from US$115 bn to US$125 bn.
- **TSMC**: November 2026 revenue was NT$561.9 bn (+63.5% YoY); January-November cumulative +45.3%.

### 0.3 Market: valuations cut first

| Index / ETF | 2026-12-18 | vs 52-week high | 1 year |
|-----------|-----------|-------------|--------|
| Philadelphia Semiconductor Index (^SOX) | 10,194 | −30.3% | +44.2% |
| Nasdaq 100 (^NDX) | 27,827 | −10.9% | +9.8% |
| SMH (VanEck Semiconductor ETF) | 470.61 | −29.6% | +32.5% |
| E Fund CSI AI Theme ETF (159819) | 1.38 | −38.0% | −5.8% |

Source: calculated from Yahoo Finance daily data (adjusted prices).

AI stocks fell sharply three times in December: on the 4th, 10th and 11th. On December 4 NVIDIA closed down 7.81%. The triggers were news that NVIDIA would file its 10-Q late, a WSJ report that OpenAI missed its revenue target, and a weak November jobs report. In Hong Kong, Tencent fell on November 19-20 after Q3 revenue growth of about 8% (below expectations) and capex up 520% YoY, and the Hang Seng Index entered a technical bear market.

### 0.4 NVIDIA governance timeline

| Date | Event | Source |
|------|------|------|
| 2026-11-08 | Board starts an independent investigation into CEO Jensen Huang's relationship with a former Megaspeed executive, and whether company policy and export-control rules were broken | NVIDIA 10-Q |
| 2026-11-12 | Huang resigns as CEO; CFO Colette Kress becomes interim CEO | Yahoo Finance, CNBC |
| 2026-11-17 | FY27Q3 results: revenue US$115.8 bn; Q4 guidance US$130 bn ±3% (excludes China data center compute revenue) | NVIDIA IR press release |
| Late November | Huang reinstated (less than two weeks after resigning) | Yahoo Finance, TechCrunch |
| 2026-12-04 | Files NT 10-Q, citing a "material weakness" in internal controls; needs a 5-day extension | SEC EDGAR, CFO Dive |
| 2026-12-09 | Files the 10-Q less than 50 minutes before the deadline; discloses multiple securities class actions and shareholder derivative suits, investigations by three US agencies, and possible export-control fines; says prior financial statements need no restatement | SEC EDGAR, CNBC |
| Ongoing | Subpoenas from the New York and California attorneys general | Yahoo Finance, Quartz |

---

## Layer 1: full-market scan

### 1.1 Method

1. **Candidate list**: 96 listed companies grouped by value-chain segment, plus Anthropic (ANT, listed 11-19) and SpaceX (SPCX, which now includes xAI, listed in June), both new in 2026, for **98 tickers** in total (SMIC is listed in both Shanghai and Hong Kong and counts once, so there are 97 companies). Markets: US, China A, Hong Kong, Taiwan, Korea, Japan, Europe.
2. **Pool rules (A ∪ B ∪ C)**:
   - **Class A (trading activity)**: average daily traded value over the last 30 trading days; top 20 outside China + top 10 in China (A-shares/Hong Kong);
   - **Class B (gainers)**: top 12 by 30-day return ∪ top 12 by 90-day return (ranked across the whole list);
   - **Class C (market cap anchor)**: US-dollar market cap; top 25 outside China + top 10 in China.
   - The skill suggests "top 30 in each market", but with only 98 candidates that would put almost every company into the pool and the screen would lose its purpose. The rules were tightened in the proportions above so that the pool falls in the 30-60 range.
3. **Result**: **55 companies in the pool** (US/ADR 32, China A 11, Hong Kong 5, Taiwan 3, Korea 2, Japan 2).
4. **AI revenue share**: the author's **estimate** from segment disclosures and public information, used only to flag "not pure-play" names (direct AI revenue < 30%). Upstream equipment and EDA companies are marked "indirect" and are not flagged as not pure-play.
5. **Anthropic conflict of interest**: see the note at the start of the report. Anthropic entered the pool only through the Class A rule (average daily traded value US$26.2 bn) and the Class C rule (market cap US$2.07 tn). In Layer 2 it was tested with the same metrics as everyone else.

### 1.2 Scan pool (55 companies, by US-dollar market cap)

| # | Company | Ticker | Market | Market cap (US$ bn) | Business in one line | AI revenue share (estimate) | 30-day | 90-day | vs 52-week high | Entry class |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Alphabet | GOOGL | US | 3,472.9 | Search ads + Google Cloud + TPU + Gemini | Cloud ~24%; rest is AI-enabled ads | 0% | -20% | -30% | AC |
| 2 | NVIDIA | NVDA | US | 3,389.3 | AI accelerators + networking + CUDA software | Data center 93% (FY27Q3) | -6% | -38% | -41% | AC |
| 3 | Microsoft | MSFT | US | 3,357.8 | Azure + Office/Copilot + ~24% OpenAI stake | Intelligent Cloud ~40% | -11% | -10% | -18% | AC |
| 4 | Amazon | AMZN | US | 2,858.8 | E-commerce + AWS + Trainium chips | AWS ~18% ⚠ not pure-play | -1% | 2% | -7% | AC |
| 5 | SpaceX (incl. xAI) | SPCX | US | 2,091.5 | Launch + Starlink + xAI (Grok) | Insufficient data (xAI merged in) | 7% | 1% | -27% | AC |
| 6 | Anthropic | ANT | US | 2,072.8 | Claude models (API, subscriptions, enterprise) | ~100% | - | - | 0% | AC |
| 7 | Broadcom | AVGO | US | 1,870.8 | Custom AI chips (XPU) + Ethernet switch chips + VMware | AI semis 63% (FY26Q4) | 10% | 8% | -18% | ABC |
| 8 | TSMC (ADR) | TSM (ADR) | US | 1,841.5 | Global foundry, leading-edge nodes / CoWoS packaging | HPC ~60% | -2% | -20% | -27% | AC |
| 9 | Meta | META | US | 1,821.2 | Social media ads, in-house AI infrastructure | Direct AI revenue <10% ⚠ not pure-play | 16% | -4% | -8% | AC |
| 10 | Micron | MU | US | 911.7 | DRAM/HBM/NAND memory | Data center ~55% | 14% | -23% | -34% | AC |
| 11 | Samsung Electronics | 005930.KS | Korea | 861.0 | Memory + phones + displays + foundry | AI-related ~30% | -10% | -29% | -50% | C |
| 12 | AMD | AMD | US | 848.8 | CPUs + Instinct GPUs | Data center ~50% | -3% | -17% | -21% | AC |
| 13 | SK Hynix | 000660.KS | Korea | 641.3 | DRAM/HBM/NAND, No. 1 in HBM | Data center/HBM ~60% | 6% | -29% | -57% | AC |
| 14 | ASML | ASML | US | 552.9 | Lithography, sole EUV supplier | Indirect (leading-edge capacity) | 3% | -16% | -28% | C |
| 15 | Cisco | CSCO | US | 516.3 | Networking + security software | AI infrastructure orders ~10% ⚠ not pure-play | 35% | 18% | 0% | ABC |
| 16 | Palantir | PLTR | US | 492.2 | AIP data/AI platform software | ~100% (AI software) | 30% | 12% | -2% | ABC |
| 17 | Tencent | 0700.HK | Hong Kong | 391.9 | Social, games, ads, Tencent Cloud | Direct AI revenue <10% ⚠ not pure-play | -2% | -19% | -46% | AC |
| 18 | Oracle | ORCL | US | 378.2 | Database + OCI cloud (large OpenAI contract) | OCI ~30% | 6% | -19% | -51% | AC |
| 19 | Intel | INTC | US | 312.5 | CPUs + foundry | Data center ~30% | 8% | -52% | -58% | AC |
| 20 | Arista | ANET | US | 285.8 | Data center Ethernet switches | AI back-end networking ~40% | 17% | 10% | 0% | BC |
| 21 | Applied Materials | AMAT | US | 258.4 | Deposition/etch and other wafer equipment | Indirect; leading-edge logic/HBM ~40% | -7% | -29% | -54% | C |
| 22 | Lam Research | LRCX | US | 246.3 | Etch/deposition equipment | Indirect; leading-edge logic/HBM ~40% | -7% | -35% | -54% | C |
| 23 | Dell | DELL | US | 220.9 | AI servers + PCs | AI servers ~40% | 13% | -38% | -40% | AC |
| 24 | Arm | ARM | US | 208.9 | CPU instruction-set IP licensing | Data center royalties ~15% ⚠ not pure-play | 7% | -40% | -56% | C |
| 25 | Alibaba | 9988.HK | Hong Kong | 207.0 | E-commerce + Alibaba Cloud + Qwen | Cloud ~15% ⚠ not pure-play | 1% | -25% | -53% | C |
| 26 | KLA | KLAC | US | 199.1 | Metrology/inspection equipment | Indirect | 5% | -17% | -49% | C |
| 27 | Amphenol | APH | US | 194.1 | Connectors/cables | IT datacom ~35% | 3% | -2% | -11% | C |
| 28 | AppLovin | APP | US | 162.9 | AI-driven mobile ad platform | Ad engine is itself an AI model | 26% | 49% | -33% | B |
| 29 | Marvell | MRVL | US | 157.6 | Custom ASICs + electro-optical DSPs | Data center ~75% | 20% | -32% | -45% | A |
| 30 | SMIC (A/H combined) | 688981.SH | China A | 153.7 | Mainland China's largest foundry | Indirect | -2% | 5% | -30% | ABC |
| 31 | Advantest | 6857.T | Japan | 130.1 | SoC/memory testers | AI/HPC test ~60% | 8% | -6% | -30% | A |
| 32 | Foxconn Industrial Internet (FII) | 601138.SH | China A | 113.8 | AI server/switch contract manufacturing | Cloud computing ~60% | 2% | -38% | -52% | C |
| 33 | Synopsys | SNPS | US | 91.5 | EDA + IP | Indirect | 11% | 20% | -10% | B |
| 34 | Cadence | CDNS | US | 89.0 | EDA + IP + simulation | Indirect | 6% | 10% | -22% | B |
| 35 | Cambricon | 688256.SH | China A | 88.3 | Domestic Chinese AI chips (Siyuan) | ~100% | 1% | -10% | -41% | AC |
| 36 | Xiaomi | 1810.HK | Hong Kong | 79.5 | Phones + IoT + EVs | <5% ⚠ not pure-play | -15% | -8% | -40% | C |
| 37 | Zhongji Innolight | 300308.SZ | China A | 79.1 | 800G/1.6T optical modules | ~90% | 11% | -48% | -67% | AC |
| 38 | Monolithic Power | MPWR | US | 75.0 | Power management chips | Enterprise data ~30% | 17% | 21% | -9% | B |
| 39 | Hygon | 688041.SH | China A | 68.4 | Domestic x86 CPUs + DCUs | DCU ~50% | 9% | -12% | -47% | C |
| 40 | Lumentum | LITE | US | 62.7 | Optical chips/modules/OCS | Cloud & AI ~70% | 25% | -28% | -39% | B |
| 41 | Naura | 002371.SZ | China A | 60.5 | Domestic Chinese equipment platform | Indirect | -6% | -11% | -40% | AC |
| 42 | Coherent | COHR | US | 57.8 | Optical modules + lasers + materials | Datacom ~50% | 38% | -9% | -31% | B |
| 43 | Eoptolink | 300502.SZ | China A | 41.1 | 800G/1.6T optical modules | ~90% | 18% | -51% | -68% | A |
| 44 | AMEC | 688012.SH | China A | 39.3 | Domestic Chinese etch/MOCVD equipment | Indirect | 7% | -15% | -42% | A |
| 45 | Cerebras | CBRS | US | 34.6 | Wafer-scale AI chips + inference cloud | ~100% | 51% | -32% | -54% | B |
| 46 | Zhipu AI | 2513.HK | Hong Kong | 31.7 | GLM large models | ~100% | 42% | -35% | -79% | B |
| 47 | CoreWeave | CRWV | US | 31.3 | GPU cloud (neocloud) | ~100% | 16% | -35% | -60% | A |
| 48 | Accton | 2345.TW | Taiwan | 31.2 | White-box data center switches | AI networking ~60% | 36% | 0% | -33% | B |
| 49 | Global Unichip (GUC) | 3443.TW | Taiwan | 27.4 | ASIC design services (TSMC affiliate) | AI ASIC ~70% | 13% | 10% | -22% | B |
| 50 | TFC Optical (Tianfu) | 300394.SZ | China A | 24.6 | Passive/active optical components | ~80% | 38% | -41% | -57% | AB |
| 51 | GigaDevice | 603986.SH | China A | 23.6 | NOR Flash/MCU/niche DRAM | <20% ⚠ not pure-play | 3% | -37% | -73% | A |
| 52 | Lasertec | 6920.T | Japan | 21.3 | EUV mask inspection | Indirect | 17% | 11% | -33% | B |
| 53 | Yuanjie Semiconductor | 688498.SH | China A | 14.8 | Optical chips (DFB/EML/CW lasers) | ~60% | 26% | -53% | -58% | AB |
| 54 | Alchip | 3661.TW | Taiwan | 12.0 | AI ASIC design services | ~80% | 27% | 37% | -14% | B |
| 55 | MiniMax | 0100.HK | Hong Kong | 9.8 | Multimodal large models | ~100% | 91% | -28% | -82% | B |

Notes:
- Returns are calculated from adjusted closing prices. Anthropic has been listed for less than 30 days, so its 30-day and 90-day returns are blank and its distance from the high is measured since listing.
- "⚠ not pure-play": estimated direct AI revenue share < 30%.
- Market caps are from Yahoo Finance, converted at the rates in the header. TSMC is shown at its ADR market cap (US$1,841.5 bn); at the Taiwan local price it is US$1,666.3 bn. The difference is the ADR premium of about 10.5%.

### 1.3 Not in the pool (42 companies) and why

These companies are on the candidate list but did not rank high enough in Class A, B or C (US-dollar market cap in brackets, US$ bn):

Qualcomm (QCOM, 180.7), MediaTek (2454.TW, 175.3), SoftBank Group (9984.T, 149.2), Salesforce (CRM, 125.5), Tokyo Electron (8035.T, 120.3), Snowflake (SNOW, 105.0), Hon Hai (2317.TW, 94.7), ServiceNow (NOW, 82.5), Delta Electronics (2308.TW, 82.5), Adobe (ADBE, 79.8), Vertiv (VRT, 73.9), ASE Technology (3711.TW, 70.2), HPE (HPE, 63.5), Astera Labs (ALAB, 42.1), Elite Material (2383.TW, 41.0), Teradyne (TER, 38.3), Quanta (2382.TW, 34.8), Disco (6146.T, 31.3), Nebius (NBIS, 31.1), Celestica (CLS, 30.7), Asia Vital Components (3017.TW, 29.9), Wiwynn (6669.TW, 28.3), Montage Technology (688008.SH, 27.3), MetaX (688802.SH, 24.3), WUS Printed Circuit (002463.SZ, 23.6), Moore Threads (688795.SH, 23.5), Ibiden (4062.T, 21.3), Baidu (9888.HK, 20.9), Credo (CRDO, 19.4), Victory Giant (300476.SZ, 19.0), Hua Hong (1347.HK, 18.2), Sugon (603019.SH, 17.5), Super Micro (SMCI, 17.2), Wistron (3231.TW, 15.4), Kingsoft Office (688111.SH, 14.5), Fabrinet (FN, 13.8), iFlytek (002230.SZ, 12.5), BE Semiconductor (BESI.AS, 12.3), Inspur (000977.SZ, 10.3), Biren (6082.HK, 5.8), SenseTime (0020.HK, 5.2), Kingsoft Cloud (3896.HK, 2.2).

Qualcomm and MediaTek were pushed out of the Class C top 25 when Anthropic and SpaceX were added. This follows the rules. Both have an estimated direct AI revenue share below 10%.

**Self-check — companies kept out by the rules whose quality metrics may be good**: Tokyo Electron (ROE 34%, debt ratio 31%), Disco (ROE 29%), BE Semiconductor (ROE 57%), Delta Electronics (ROE 33%, operating cash flow / net income 1.48). These four are out only because market cap, traded value and returns were not near the top, not because quality is lacking. They can be studied separately with `/investment-research`.

### 1.4 Unlisted companies / future IPO candidates

| Company | Latest valuation | Status | Source |
|------|---------|------|------|
| OpenAI | US$852 bn (March 2026 round) | Reported to have filed confidentially for an IPO; November revenue almost 20% below internal target; new funding round cut from US$30 bn to US$20 bn | News reports (via WSJ); IPO timing not confirmed |
| Kunlunxin (Baidu spin-off) | Broker estimates about US$37-50 bn (**estimate**, not official) | Confidential Hong Kong A1 filing in January 2026; STAR Market tutoring registration in May; pursuing A+H listing | 36Kr, Wallstreetcn |
| Enflame | Not disclosed | Completed STAR Market listing tutoring | News reports |
| Nscale | IPO target about US$35 bn (reported) | Data center construction delayed, weakening the IPO story | The Information (paywall, headline only) |
| Moonshot AI | No reliable data found | Its Kimi K3 model raised market concern about the cost of US AI infrastructure in July 2026 | Insufficient data |

---

## Layer 2: 5 hard-metric screen

### 2.1 Metric definitions

| # | Metric | ✓ Pass | △ Near | ✗ Fail | Data basis |
|---|------|-------|-------|---------|---------|
| 1 | PE valuation | TTM PE ≤ 25; or PEG ≤ 1.5 and forward PE ≤ 30 | TTM PE ≤ 35; or PEG ≤ 2.0 and forward PE ≤ 40 | Otherwise, or loss-making | TTM PE = market cap ÷ TTM net income attributable to shareholders (same currency). **PEG = forward PE ÷ (next-fiscal-year consensus EPS growth × 100)**; both on a non-GAAP basis (Yahoo Finance consensus); an **estimate** |
| 2 | ROE | > 15% | 12-15% | < 12% | TTM net income ÷ average of current equity and equity 4 quarters ago |
| 3 | Operating cash flow / net income | ≥ 0.70 | 0.60-0.70 | < 0.60 | US/Taiwan/Japan/Korea: TTM; China A: first three quarters of 2026 cumulative (Eastmoney); Hong Kong: latest fiscal year |
| 4 | Debt ratio | < 60% | 60-65% | > 65% | Latest quarter total liabilities ÷ total assets |
| 5 | Quick moat rating | ★★★ or higher | — | ★★ or lower | Author's qualitative judgment (five moat types) |

**Notes on the basis**:
- The skill does not define PEG. The first draft used "TTM GAAP PE ÷ (forward non-GAAP EPS ÷ TTM GAAP EPS − 1)". Mixing GAAP and non-GAAP inflated growth for Broadcom, Synopsys and Marvell to 230%-460%. The final version uses forward PE and forward growth on the same basis.
- NVIDIA's Yahoo quarterly data stop at the July 2026 quarter (because of the late 10-Q). This report recalculates from the FY27Q3 10-Q filed on 2026-12-09 in SEC XBRL: TTM net income US$226.26 bn, operating cash flow US$158.86 bn, debt ratio 28.4%.
- During the data audit, Yahoo quarterly tables for 10 more companies were found to be one quarter behind their latest filings (Amazon, Broadcom, Marvell, Micron, Applied Materials, Synopsys, Dell, Oracle, Amphenol, Samsung Electronics). For these 10, Yahoo's aggregated TTM net income and operating cash flow are used instead (marked "TTM*" in the table); Amazon, Applied Materials, Marvell and Broadcom were checked against SEC XBRL. After the correction, Amazon moved from "Keep (yellow)" to passing all 5, and Marvell was dropped because its ROE fell to 9%.
- Memory companies are at peak earnings, which pushes their current PE down. They are scored as usual in the standard channel and assessed separately in the cyclical channel (2.4, Layer 6).

### 2.2 Screen results (55 companies)

| Company | PE (TTM) | PEG (estimate) | ROE (TTM) | Operating cash flow / net income (basis) | Debt ratio | Moat | Five results | ★★★ bar | ★★★★ bar | Reason / note |
|---|---|---|---|---|---|---|---|---|---|---|
| Alphabet | 14.8 | - | 44% | 0.76 (TTM) | 32% | ★★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass. Note: TTM net income includes about US$130.7 bn of non-operating gains; without them PE is about 26.7 (estimate), see 3.1 |
| NVIDIA | 15.0 | 0.12 | 113% | 0.70 (TTM) | 28% | ★★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass. Cash flow / net income of 0.70 is exactly on the line (receivables up 111% in 9 months); governance events in 3.2 |
| Microsoft | 23.5 | 0.89 | 34% | 1.37 (TTM) | 40% | ★★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass |
| Amazon | 21.2 | - | 27% | 1.25 (TTM*) | 51% | ★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass (TTM* checked against SEC). TTM net income includes about US$69.8 bn of pre-tax non-operating gains; core PE about 33× (estimate), see 3.10 |
| SpaceX (incl. xAI) | - | - | -2% | - (TTM) | 30% | ★★★★ | ✗✗✗✓✓ | Drop | Drop | TTM net income negative (−US$3.43 bn, Yahoo total) ✗, ROE ✗, cash flow ✗; AI revenue share data insufficient, not pure-play |
| Anthropic | - | - | - | - (TTM) | 197% | ★★★ | ✗✗✗✗✓ | Drop | Drop | TTM loss and negative equity (pre-IPO basis) ✗; listed only 1 month; conflict-of-interest note in 1.1 |
| Broadcom | 41.1 | 0.23 | 47% | 1.04 (TTM*) | 47% | ★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass (TTM PE 41.1 on FY26 annual report; PEG basis: forward PE 12.7 ÷ next-year EPS growth 55%) |
| TSMC (ADR) | 24.1 | 0.45 | 42% | 1.24 (TTM) | 30% | ★★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass. ADR PE 24.1; Taiwan local-share PE 21.8 |
| Meta | 24.2 | 1.23 | 32% | 1.77 (TTM) | 43% | ★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass |
| Micron | 7.2 | 0.28 | 104% | 1.02 (TTM*) | 31% | ★★★ | ✓✓✓✓✓ | Keep | Drop | PE 7.2 on peak earnings; moat ★★★, dropped at the ★★★★ bar; moved to the cyclical channel |
| Samsung Electronics | 6.1 | 0.04 | 42% | 1.44 (TTM*) | 22% | ★★★ | ✓✓✓✓✓ | Keep | Drop | Same as above, peak memory earnings; dropped at the ★★★★ bar; moved to the cyclical channel |
| AMD | 111.4 | 0.25 | 12% | 1.20 (TTM) | 28% | ★★★ | ✓✗✓✓✓ | Drop | Drop | ROE 12% ✗ (diluted by Xilinx acquisition goodwill) |
| SK Hynix | 4.6 | 0.05 | 92% | 0.88 (TTM) | 21% | ★★★ | ✓✓✓✓✓ | Keep | Drop | PE 4.6 on peak earnings; dropped at the ★★★★ bar; moved to the cyclical channel |
| ASML | 38.5 | 0.60 | 66% | 1.69 (TTM) | 63% | ★★★★★ | ✓✓✓△✓ | Keep (yellow) | Keep (yellow) | Debt ratio 63% △ (customer prepayments, not interest-bearing debt); yellow after ★★★★ → watch list |
| Cisco | 34.5 | 2.07 | 30% | 1.02 (TTM) | 60% | ★★★ | △✓✓△✓ | Drop | Drop | PE 34.5 △ + debt ratio 60% △; two near-misses → dropped |
| Palantir | 134.1 | 1.58 | 41% | 1.12 (TTM) | 15% | ★★★★ | ✗✓✓✓✓ | Drop | Drop | PE 134 ✗ |
| Tencent | 12.0 | 113.57 | 21% | 1.35 (FY 2025) | 43% | ★★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass; AI revenue share <10%, not pure-play |
| Oracle | 21.6 | 0.34 | 32% | 2.93 (TTM*) | 78% | ★★★★ | ✓✓✓✗✓ | Drop | Drop | Debt ratio 78% ✗ (borrowing to build OCI data centers) |
| Intel | - | 1.58 | -11% | 6.79 (FY 2023) | 42% | ★★ | ✗✗✓✓✗ | Drop | Drop | Loss ✗, moat ★★ |
| Arista | 60.1 | 0.97 | 34% | 1.10 (TTM) | 35% | ★★★★ | △✓✓✓✓ | Keep (yellow) | Keep (yellow) | PE 60 △ (PEG 0.97 but forward PE 37 >30); yellow after ★★★★ → watch list |
| Applied Materials | 25.6 | 0.47 | 43% | 0.88 (TTM*) | 41% | ★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass |
| Lam Research | 29.1 | 0.62 | 70% | 0.90 (TTM) | 47% | ★★★★ | ✓✓✓✓✓ | Keep | Keep | All pass |
| Dell | 14.2 | 1.27 | -300% | 1.00 (TTM*) | 101% | ★★ | ✓✗✓✗✗ | Drop | Drop | Negative equity (ROE not meaningful), debt ratio 101% ✗ |
| Arm | 223.2 | 1.72 | 11% | 1.85 (TTM) | 20% | ★★★★★ | ✗✗✓✓✓ | Drop | Drop | PE 223 ✗, ROE 11% ✗ |
| Alibaba | 11.9 | 0.21 | 11% | 0.72 (TTM) | 42% | ★★★ | ✓✗✓✓✓ | Drop | Drop | ROE 11% ✗ |
| KLA | 37.9 | 0.98 | 91% | 0.86 (TTM) | 65% | ★★★★★ | ✓✓✓△✓ | Keep (yellow) | Keep (yellow) | Debt ratio 65% △; yellow after ★★★★ → watch list |
| Amphenol | 32.7 | 0.73 | 40% | 1.09 (TTM*) | 63% | ★★★★ | ✓✓✓△✓ | Keep (yellow) | Keep (yellow) | Debt ratio 63% △; yellow after ★★★★ → watch list |
| AppLovin | 32.5 | 0.84 | 210% | 0.98 (TTM) | 62% | ★★★ | ✓✓✓△✓ | Keep (yellow) | Drop | Debt ratio 62% △; dropped at the ★★★★ bar |
| Marvell | 110.0 | 0.20 | 9% | 1.67 (TTM*) | 33% | ★★★ | ✓✗✓✓✓ | Drop | Drop | ROE 9% ✗ (FY27 first-three-quarter net income US$1.04 bn, −54% YoY) |
| SMIC (A/H combined) | 130.6 | 3.50 | 3% | 3.91 (9M 2026) | 34% | ★★★ | ✗✗✓✓✓ | Drop | Drop | PE 131 ✗, ROE 3% ✗ |
| Advantest | 36.6 | 3.42 | 65% | 0.88 (TTM) | 34% | ★★★★ | ✗✓✓✓✓ | Drop | Drop | PE 37 and PEG 3.4 ✗ |
| Foxconn Industrial Internet (FII) | 14.3 | 0.46 | 31% | 0.08 (9M 2026) | 67% | ★★ | ✓✓✗✗✗ | Drop | Drop | Cash flow / net income 0.08 ✗, debt ratio 67% ✗ |
| Synopsys | 115.8 | 0.91 | 3% | 4.17 (TTM*) | 35% | ★★★★★ | ✓✗✓✓✓ | Drop | Drop | ROE 3% ✗ (equity expanded after the Ansys acquisition) |
| Cadence | 64.5 | 1.93 | 23% | 1.43 (TTM) | 44% | ★★★★★ | △✓✓✓✓ | Keep (yellow) | Keep (yellow) | PE 64 △ (PEG 1.93); yellow after ★★★★ → watch list |
| Cambricon | 141.8 | 0.35 | 38% | 0.06 (9M 2026) | 32% | ★★★ | ✗✓✗✓✓ | Drop | Drop | PE 142 ✗, 9M 2026 cash flow / net income 0.06 ✗ |
| Xiaomi | - | 0.44 | 18% | 0.82 (FY 2025) | 48% | ★★★ | ✗✓✓✓✓ | Drop | Drop | No TTM PE ✗ (half-year reporting basis); AI share <5% |
| Zhongji Innolight | 20.5 | 0.07 | 44% | 0.36 (9M 2026) | 23% | ★★★ | ✓✓✗✓✓ | Drop | Drop | 9M 2026 cash flow / net income 0.36 ✗ (inventory and prepayment build-up) |
| Monolithic Power | 83.6 | 0.55 | 25% | 0.97 (TTM) | 20% | ★★★★ | △✓✓✓✓ | Keep (yellow) | Keep (yellow) | PE 84 △ (PEG 0.55 but forward PE 33 >30); yellow after ★★★★ → watch list |
| Hygon | 133.5 | 0.95 | 14% | -0.86 (9M 2026) | 25% | ★★★ | ✗△✗✓✓ | Drop | Drop | PE 134 ✗, 9M 2026 operating cash flow negative ✗ |
| Lumentum | - | 0.29 | -246% | 4.88 (FY 2025) | 37% | ★★★ | ✗✗✓✓✓ | Drop | Drop | TTM loss ✗ |
| Naura | 70.1 | 0.65 | 15% | 1.04 (9M 2026) | 50% | ★★★ | △✓✓✓✓ | Keep (yellow) | Drop | PE 70 △; dropped at the ★★★★ bar |
| Coherent | 60.1 | 0.35 | 10% | -0.06 (TTM) | 42% | ★★★ | ✓✗✗✓✓ | Drop | Drop | ROE 10% ✗, negative cash flow ✗ |
| Eoptolink | 18.9 | 0.03 | 73% | 0.13 (9M 2026) | 37% | ★★ | ✓✓✗✓✗ | Drop | Drop | 9M 2026 cash flow / net income 0.13 ✗, moat ★★ |
| AMEC | 52.3 | 1.42 | 19% | -0.03 (9M 2026) | 22% | ★★★ | ✗✓✗✓✓ | Drop | Drop | PE 52 with no usable PEG ✗, negative cash flow ✗ |
| Cerebras | - | 0.13 | -14% | -0.11 (FY 2025) | 23% | ★★ | ✗✗✗✓✗ | Drop | Drop | Loss ✗ |
| Zhipu AI | - | - | - | - (TTM) | 54% | ★★ | ✗✗✗✓✗ | Drop | Drop | Loss, negative equity ✗ |
| CoreWeave | - | - | -64% | - (TTM) | 96% | ★★ | ✗✗✗✗✗ | Drop | Drop | Loss, debt ratio 96% ✗ |
| Accton | 25.3 | 0.49 | 67% | -0.23 (TTM) | 64% | ★★★ | ✓✓✗△✓ | Drop | Drop | TTM operating cash flow negative ✗ |
| Global Unichip (GUC) | 136.6 | 0.31 | 50% | 0.59 (TTM) | 66% | ★★★ | ✗✓✗✗✓ | Drop | Drop | PE 137 ✗, debt ratio 66% ✗ |
| TFC Optical (Tianfu) | 62.5 | 0.17 | 47% | 0.70 (9M 2026) | 20% | ★★★ | ✓✓✓✓✓ | Keep | Drop | All pass (PEG 0.17, only 3 analysts); moat ★★★, dropped at the ★★★★ bar |
| GigaDevice | 13.6 | - | 25% | 0.91 (9M 2026) | 12% | ★★★ | ✓✓✓✓✓ | Keep | Drop | All pass (memory price rise, 9M 2026 net income +922%); dropped at the ★★★★ bar; moved to the cyclical channel |
| Lasertec | 49.6 | 0.72 | 31% | 1.18 (TTM) | 35% | ★★★★ | △✓✓✓✓ | Keep (yellow) | Keep (yellow) | PE 50 △; yellow after ★★★★ → watch list |
| Yuanjie Semiconductor | 89.5 | 0.23 | 39% | 0.84 (9M 2026) | 28% | ★★★ | △✓✓✓✓ | Keep (yellow) | Drop | PE 90 △ (PEG 0.23, 1 analyst); dropped at the ★★★★ bar |
| Alchip | 50.8 | 0.32 | 15% | -2.29 (TTM) | 33% | ★★★ | ✓✓✗✓✓ | Drop | Drop | TTM operating cash flow negative ✗ |
| MiniMax | - | - | - | - (TTM) | 21% | ★★ | ✗✗✗✓✗ | Drop | Drop | Loss ✗ |

### 2.3 Screen summary: three rounds of tightening

| Round | Rule | Kept |
|------|------|-------|
| Round 1 | Pass all 5 → keep; 4 pass + 1 near → keep (yellow); otherwise drop | **25** (> 12, tightening triggered) |
| Round 2 | Raise the moat bar to ★★★★ (rule in the skill) | **17** (still > 12) |
| Round 3 | Keep only companies with all 5 ✓; yellow names go to a "watch list" (author's added rule; the skill does not say what to do if the count is still too high after round 2) | **10** |

**The 10 companies going to Layer 3**: Alphabet, NVIDIA, Microsoft, Amazon, Broadcom, TSMC, Meta, Tencent, Applied Materials, Lam Research.

**Watch list (7 companies; 4 pass + 1 near at the ★★★★ bar)**: ASML (debt ratio 63%, mostly customer prepayments), Arista (PE 60), KLA (debt ratio 65%), Amphenol (debt ratio 63%), Cadence (PE 64), Monolithic Power (PE 84), Lasertec (PE 50).

**The 30 companies dropped in round 1, counted by failed metric** (a company can fail more than one):

| Failed metric | Companies | Examples |
|-------------|-------|------|
| PE (including losses) | 17 | Palantir (134×), Arm (223×), Cambricon (142×), Hygon (134×), Anthropic (loss) |
| Operating cash flow / net income | 16 | Zhongji Innolight (0.36), Eoptolink (0.13), FII (0.08), Alchip (−2.29) |
| ROE | 16 | AMD (12%), Marvell (9%), Synopsys (3%), Alibaba (11%) |
| Moat ★★ or lower | 8 | Intel, Dell, CoreWeave, FII, Eoptolink |
| Debt ratio | 6 | Oracle (78%), Dell (101%), CoreWeave (96%) |
| No ✗ but 2 near-misses | 1 | Cisco (PE 34.5, debt ratio 60%) |

**Both sides**:
- The data show that Layer 2 eventually dropped all 11 China A-shares. Seven failed in round 1 on cash flow or valuation (Zhongji Innolight, Eoptolink, FII, Cambricon, Hygon, AMEC, SMIC). Four were dropped when the moat bar was raised to ★★★★ (TFC Optical, GigaDevice, Naura, Yuanjie). This is not because A-share data are scarce: A-share data were taken company by company from Eastmoney Q3 reports and cross-checked against Yahoo.
- On the other hand, weak cash flow at A-share optical module makers is partly due to inventory and prepayments rising during a period of fast capacity expansion (Zhongji Innolight's Q3 report shows investing cash flow of −RMB 12.4 bn and financing cash flow of +RMB 47.9 bn). If cash flow returns to about 1× after the expansion, the Layer 2 conclusion would change. This is a "present bias" risk and is listed in 5.5 as data to update.

### 2.4 Cyclical mode: on / off

- **AI full value chain as a whole: off**. It is not one of the asset-heavy cyclical industries listed in C.2, and aggregate profit (dominated by hyperscalers) has not fallen ≥ 50% from a peak in the last 15 years.
- **Memory sub-industry (DRAM/NAND/HBM/NOR): on**. It meets condition 1 of C.2: Micron had a FY2023 net loss of US$5.83 bn (FY2022 net income US$8.69 bn), SK Hynix's 2023 ROE was −15.7%, and industry profit fell more than 100% from its peak.
- **Companies covered**: Micron, SK Hynix, Samsung Electronics, GigaDevice (all memory companies in the pool). Results are in Layer 6.

---

## Layer 3: detailed analysis (10 companies)

### 3.1 Alphabet (GOOGL.US)

**Business model in one line**: sells advertising on Search, YouTube and Android traffic (about three quarters of revenue), and rents compute and models to companies and AI labs through Google Cloud (in-house TPU + Gemini).

**Financial quality** (SEC XBRL):
- Revenue for the first three quarters of 2026: US$357.27 bn, +23.6% YoY; operating income US$121.04 bn, +30.0% YoY.
- Q3 2026 Google Cloud revenue US$30.7 bn (+103% YoY), operating margin 36.2% (23.7% a year earlier), backlog US$561 bn.
- **Key change**: earnings quality. Of TTM net income of US$235.69 bn, US$130.66 bn is pre-tax non-operating gains (Q1 2026 US$37.7 bn, Q2 US$98.0 bn, mainly fair-value changes on investments). TTM operating cash flow is US$179.55 bn and capex US$159.80 bn, leaving free cash flow of only US$19.7 bn.

**Moat depth**: search distribution (default entry point on Android/Chrome) + data scale + TPU vertical integration. The TPU makes Alphabet one of the few hyperscalers that does not depend fully on NVIDIA. In 5 years: the cloud and TPU parts will probably still be there; the search part is uncertain.

**Main risks**:
1. Search traffic moving to conversational AI: search and YouTube ads missed expectations in Q3 2026 (investingLive). This is the first visible signal.
2. Return on capex: 2026 capex US$195-205 bn, to "increase significantly" in 2027; Q3 free cash flow was negative.
3. The cloud backlog is concentrated in a few AI companies; their ability to raise money directly affects whether orders turn into revenue.

**Valuation**: TTM GAAP PE 14.8×. Excluding non-operating gains, core PE is about 26.7× (estimate: market cap US$3,472.9 bn ÷ [operating income US$156.98 bn × 0.83]). On 2027 consensus EPS of US$14.88, forward PE is about 19.0×. Year-end PE in 2022-2025 was 19.3-29.0×. Conclusion: **fair** (GAAP PE looks cheap; the core basis is not cheap).

**To the final 3?**: **Yes** (growth). Reasons in 3.11.

---

### 3.2 NVIDIA (NVDA.US)

**Business model in one line**: sells AI training and inference systems (GPU + NVLink + networking + CUDA software stack) to cloud providers, AI labs and enterprises. Data center is 93% of revenue.

**Financial quality** (SEC XBRL, FY27Q3 ended 2026-10-25):
- FY27Q3 revenue US$115.84 bn (+103% YoY), net income US$65.29 bn. Q4 guidance US$130 bn ±3%, gross margin 71-72%.
- TTM net income US$226.26 bn, ROE about 113%, debt ratio 28.4%.
- **Key change**: working capital is growing fast. Receivables went from US$38.47 bn on 2026-01-25 to US$81.03 bn (+111%); inventory from US$21.40 bn to US$39.72 bn (+86%). TTM operating cash flow / net income is 0.70, exactly on the threshold. Measured as quarter-end receivables ÷ quarterly revenue, days sales outstanding rose from about 51 to about 64 days (estimate).

**Moat depth**: CUDA ecosystem (switching costs) + full-system design + scale priority in TSMC's CoWoS capacity. In 5 years: the ecosystem will probably still be there, but custom chips will take share — Broadcom's FY26Q4 custom accelerator revenue grew 270% YoY.

**Main risks**:
1. **Governance and legal**: board investigation of the CEO, material weakness in internal controls, investigations by three US agencies, subpoenas from the New York and California attorneys general, securities class actions, possible export-control fines (see 0.4).
2. **Customer financing chain**: OpenAI revenue below target and a smaller funding round. FY27Q3 revenue from "AI cloud, industrial and enterprise" customers was US$47.5 bn (+195% YoY); these customers are weaker at raising money than the hyperscalers.
3. **Custom-chip substitution**: Google TPU, Broadcom XPU, Amazon Trainium.

**Valuation**: TTM PE 15.0×, forward PE 8.5× (FY28 consensus EPS US$16.62). Year-end PE in FY23-FY26 was 39-115×. The share price is −41% from its 52-week high. Conclusion: **cheap, but cheap for a reason**.

**To the final 3?**: **Yes** (option, small position).

---

### 3.3 Microsoft (MSFT.US)

**Business model in one line**: sells Azure cloud, Office/Copilot subscriptions and Windows; holds about 24% of OpenAI (equity method).

**Financial quality**: FY2026 (to June) revenue US$331.84 bn (+17.8%), net income US$133.75 bn (+31.3%). FY27Q1 Azure +48%, Microsoft Cloud US$63.9 bn (+30%), commercial RPO US$677 bn (+73%). TTM operating cash flow / net income 1.37, among the best in the pool.

**Moat depth**: enterprise software switching costs (Office, Windows, Azure AD) ★★★★★; probably still there in 5 years.

**Main risks**:
1. **OpenAI counterparty concentration**: FY27Q1 revenue from OpenAI US$10.0 bn (about 10.8% of quarterly revenue), receivables US$7.2 bn. OpenAI's annualized revenue is almost 20% below target and its funding round has shrunk.
2. Capex: FY27Q2 expected above US$50 bn.
3. Speed of Copilot monetization.

**Valuation**: TTM PE 23.5×, forward 18.6×. Year-end PE in FY2023-FY2025 was 35-38×. Conclusion: **fair to cheap**.

**To the final 3?**: **No; listed as the backup for Alphabet**. Their forward PEs are close (18.6 vs about 19), Microsoft converts profit into cash better (1.37 vs 0.76), and it has no search-diversion problem. On the other hand, Microsoft's largest incremental AI customer, OpenAI, is growing below target with a smaller funding round, and OpenAI's share of RPO is not disclosed. The author has medium confidence in this choice.

---

### 3.4 Broadcom (AVGO.US)

**Business model in one line**: designs custom AI accelerators (XPUs) for Google, Meta and others, sells Ethernet switch chips, and owns VMware software.

**Financial quality**: FY2026 (to 2026-11-01) revenue US$106.5 bn (+67%). FY26Q4 revenue US$35.4 bn (+97%), AI semiconductors US$22.3 bn (+245%). FY27Q1 guidance: revenue US$38.7 bn, AI revenue US$26.0 bn. FY27 AI revenue target US$125 bn. Gross margin falls from 73% in Q4 to about 71% in Q1 guidance (higher AI hardware mix).

**Moat depth**: SerDes/networking IP + switching costs from multi-generation co-design with customers ★★★★.

**Main risks**: (1) high customer concentration, with Google TPU the largest program; (2) ability of new customers such as OpenAI to pay; (3) debt from the VMware acquisition (debt ratio 47%).

**Valuation**: TTM GAAP PE 41.1× (FY26 net income US$45.47 bn); about 19.8× on FY27 consensus non-GAAP EPS of US$19.75. Conclusion: **fair**.

**To the final 3?**: **No**. Its business is highly correlated with Alphabet (TPU partnership) and NVIDIA (same AI accelerator demand). Adding it would raise concentration without adding diversification.

---

### 3.5 TSMC (2330.TW / TSM.US)

**Business model in one line**: manufactures leading-edge chips and CoWoS advanced packaging for chip designers worldwide, charging per wafer. NVIDIA GPUs, Broadcom XPUs, Google TPUs and AMD MI-series chips are all made at TSMC.

**Financial quality** (Yahoo Finance quarterly data, NT$):
- TTM (Q4 2025-Q3 2026) revenue NT$4,944.8 bn, gross margin 65.8%, operating margin 58.0%.
- Q3 2026 net income NT$763.1 bn, +68.7% YoY. January-November 2026 revenue +45.3% YoY; November +63.5%.
- TTM operating cash flow NT$3,127.7 bn, capex NT$1,670.1 bn, **free cash flow NT$1,457.6 bn**; operating cash flow / net income 1.24; ROE 42%; debt ratio 30%.

**Moat depth**: process leadership + scale + customer switching costs (long tape-out qualification cycles) ★★★★★. In 5 years: probably still there, if there is no geopolitical shock.

**Main risks**: (1) Taiwan Strait geopolitics; (2) a downturn in the AI capex cycle (year-end 2022 PE fell to 11.7×); (3) the new US BIS export-control rule of 2026-11-19 may delay some orders (analysts expect limited impact; the rule details were not verified for this report).

**Valuation**: local PE 21.8× (TTM EPS NT$97.47), forward 14.2×. Year-end PE in 2022-2025: 11.7 / 18.1 / 24.1 / 23.7×. ADR PE 24.1× (premium about 10.5%). Conclusion: **fair**, at the upper end of the historical range.

**To the final 3?**: **Yes** (core, Buffett type).

---

### 3.6 Meta (META.US)

**Business model in one line**: advertising on Facebook, Instagram and WhatsApp, using in-house AI to improve recommendations and ad performance.

**Financial quality**: Q3 2026 revenue US$64.6 bn (+26%), but net income only US$9.86 bn (includes a US$9.9 bn legal settlement charge). TTM net income US$75.25 bn. TTM capex US$104.4 bn, 43% of TTM revenue of US$241.6 bn — the highest among the hyperscalers in the pool. Operating cash flow / net income 1.77.

**Moat depth**: network effects ★★★★.

**Main risks**: (1) AI spending can be recovered only through advertising; there is no external cloud business; (2) legal and regulatory costs; (3) capex keeps rising.

**Valuation**: TTM PE 24.2×, forward 20.0×. Year-end PE in 2022-2025 was 14.0-28.1×. Conclusion: **fair**.

**To the final 3?**: **No**. Estimated direct AI revenue share < 10% (not pure-play); highest capex intensity with the narrowest path to recover it.

---

### 3.7 Tencent (0700.HK)

**Business model in one line**: games, advertising, fintech and Tencent Cloud inside the WeChat ecosystem.

**Financial quality**: 2025 revenue RMB 751.77 bn (+13.9%), net income RMB 224.84 bn (+15.9%), operating cash flow / net income 1.35. Q3 2026 revenue growth about 8%, below expectations; capex RMB 81.43 bn, +520% YoY (news reports). Consensus EPS growth is only +1.8% for 2026 and +0.1% for 2027 (Yahoo Finance).

**Moat depth**: WeChat network effects ★★★★★.

**Main risks**: (1) AI capex eats into profit; (2) US chip controls on China limit access to compute; (3) volatility of game revenue.

**Valuation**: TTM PE 12.0×; year-end PE in 2022-2025 was 16.4-24.8×; −45.5% from the 52-week high. Conclusion: **cheap**.

**To the final 3?**: **No**. Direct AI revenue share < 10%, so it is not a pure-play AI stock; consensus EPS barely grows in the next two years. On the other hand, by the "good company + low price" standard Tencent may be cheaper than any AI company in this funnel. That judgment is outside the AI theme of this funnel; a separate `/investment-research` run is suggested.

---

### 3.8 Applied Materials (AMAT.US)

**Business model in one line**: sells wafer fabrication equipment and services for deposition, etch, ion implantation and more.

**Financial quality**: FY2026 (to October) revenue US$34.45 bn (+21.4%), net income US$10.09 bn (+44%, SEC XBRL). FY26Q4 revenue US$10.41 bn. ROE 43%, operating cash flow / net income 0.88, debt ratio 41%.

**Moat depth**: process know-how + service revenue from the installed base ★★★★.

**Main risks**: (1) the wafer fab equipment cycle — part of current demand is memory makers reinvesting windfall profits; (2) China revenue is limited by export controls; (3) customers are concentrated in TSMC, Samsung, SK Hynix and Micron.

**Valuation**: TTM PE 25.6×, forward 13.2×. Year-end PE in FY2023-FY2026 was 16.3-30.9×. −54.5% from the 52-week high. Conclusion: **fair**.

**To the final 3?**: **No**. Strongly cyclical, and its revenue is highly correlated with TSMC's capex.

---

### 3.9 Lam Research (LRCX.US)

**Business model in one line**: sells etch and thin-film deposition equipment, with high share in memory etch (3D NAND, HBM).

**Financial quality**: FY2026 (to June) revenue US$23.23 bn (+26.0%), net income US$7.27 bn (+35.6%). September 2026 quarter revenue US$8.22 bn, net income US$2.75 bn. TTM ROE 70%, operating cash flow / net income 0.90, debt ratio 47%.

**Moat depth**: high-aspect-ratio etch technology ★★★★.

**Main risks**: the same as AMAT, and more sensitive to memory capex — if the memory cycle turns, orders will fall earlier and further.

**Valuation**: TTM PE 29.1×, forward 16.2×. −54.4% from the 52-week high. Conclusion: **fair**.

**To the final 3?**: **No**. Same reason as AMAT. If one equipment company were added to the portfolio, the data favour Lam (ROE 70%) over AMAT (ROE 41%).

---

### 3.10 Amazon (AMZN.US)

**Business model in one line**: e-commerce and advertising (most of revenue) + AWS cloud (most of profit) + in-house Trainium chips; holds an equity stake in Anthropic.

**Financial quality** (SEC XBRL):
- Revenue for the first three quarters of 2026: US$584.07 bn, +16.0% YoY. Q3 2026 revenue US$201.94 bn, +12.1% YoY.
- TTM net income US$134.78 bn, of which about US$69.8 bn is pre-tax non-operating gains (US$53.4 bn in Q2 2026 alone, mainly fair-value changes on investments). TTM operating income US$104.36 bn.
- **Key change**: TTM capex (purchases of productive assets) of US$215.19 bn exceeds operating cash flow of US$168.30 bn, so **free cash flow is about −US$46.9 bn**.

**Moat depth**: AWS scale and enterprise switching costs, e-commerce logistics network ★★★★.

**Main risks**: (1) capex exceeds operating cash flow, with an uncertain payback period; (2) profit includes large investment gains, and 2027 consensus EPS is −16% YoY; (3) competition for AI workloads (Azure +48%, Google Cloud +103%).

**Valuation**: TTM GAAP PE 21.2×. Excluding non-operating gains, core PE is about 33.0× (estimate: market cap US$2,858.8 bn ÷ [operating income US$104.36 bn × (1 − 17%)]). Forward PE 24.2×. Year-end PE in 2023-2025 was 32.2-52.4×. Conclusion: **fair to expensive** (core basis).

**To the final 3?**: **No**. Estimated direct AI revenue share about 18% (AWS), so not pure-play; free cash flow negative; the highest core PE of the three hyperscalers.

---

### 3.11 Final selection logic (by portfolio fit, not by score)

| Slot | Requirement | Candidates compared | Choice |
|------|------|---------|------|
| High certainty, low upside (Buffett type) | Widest moat, insensitive to "which chip wins" | TSMC vs Microsoft | **TSMC**: whether NVIDIA, Broadcom XPU or Google TPU wins, the chips are made at TSMC. Free cash flow is positive and equal to 0.58× net income. Microsoft's certainty is weakened by OpenAI counterparty risk |
| Medium certainty, medium upside (growth) | Demand side, own chips, fastest growth | Alphabet vs Microsoft vs Amazon vs Meta | **Alphabet**: Cloud growth +103% (Azure +48%); in-house TPU reduces dependence on NVIDIA; forward PE about 19×. Cost: search-diversion risk and negative free cash flow |
| High upside, high risk (option) | Largest gap between valuation and fundamentals | NVIDIA vs Lam Research vs Broadcom | **NVIDIA**: forward PE 8.5×, the lowest of the 10. The gap comes from two identifiable risks — governance and customer financing — not from a weaker business (Q4 guidance +12% QoQ). Lam's upside comes from the cycle and is highly correlated with TSMC's capex |

**Options rejected and why**:
- "Microsoft instead of Alphabet": valuations are close; the difference is the type of risk (OpenAI counterparty vs search diversion). Alphabet was chosen because its risk is within its own control (product competition), while Microsoft's depends on a third party's financing. Counter-argument: if search diversion speeds up, Alphabet could fall further (ads are about three quarters of revenue).
- "Final 2 + NVIDIA on the watch list": considered. NVIDIA is kept as the option slot, but with the condition "build only 1/3 until the board investigation concludes", which in effect keeps most of the position on watch.

**Portfolio correlation note**: all three depend on continued growth in AI capex. TSMC and NVIDIA are supplier and customer; Alphabet is both an NVIDIA customer and a competitor (TPU). This portfolio has no hedge against an overall decline in AI capex.

---

## Layer 4: four-master deep analysis (3 companies)

### 4.1 TSMC (2330.TW / TSM.US)

#### 4.1.1 Duan Yongping view: the nature of the business

In one line: **TSMC is the "toll gate" for the world's leading-edge chips** — chip designers design, TSMC manufactures, charges per wafer, and does not compete with its customers.

Is it a good business? The data say yes: TTM gross margin 65.8% and operating margin 58.0%, which is rare in asset-heavy manufacturing. After NT$1,670.1 bn of capex, it still has NT$1,457.6 bn of free cash flow.

Its *benfen* (staying in its proper lane) is "no chip design, no competing with customers". It has not moved away from this since 1987. Overseas fabs (US, Japan, Germany) are an expansion driven by political and customer demands. They will dilute gross margin, but they are not a move away from the core business.

Where the durability comes from: the R&D and capex barrier rises with each leading-edge node, so fewer rivals can keep up. Once a customer's chip is qualified at TSMC, moving it to another foundry is costly.

> Duan Yongping: "Do the right things, and do things right." TSMC's "right thing" is to do only foundry work.

#### 4.1.2 Buffett view: depth of the moat

| Moat | Strength | Evidence |
|-------|------|---------|
| Brand / pricing power | ★★★★ | At the peak of AI demand, gross margin rose from 59.5% in Q3 2025 to 66.4% in Q3 2026 (gross profit NT$992.4 bn ÷ revenue NT$1,494.2 bn) |
| Switching costs | ★★★★★ | Leading-edge designs are tied to process libraries; moving needs a new tape-out and qualification |
| Network effects | ★★ | The design ecosystem (EDA/IP vendors building around TSMC processes) gives a weak network effect |
| Economies of scale | ★★★★★ | TTM capex NT$1,670.1 bn; hard for any single rival to match over time |
| Technology / licence barrier | ★★★★★ | The main AI accelerator designers (NVIDIA, Broadcom, Google, AMD) all manufacture at TSMC |

Will the moat still be there in 10 years? The technology and scale parts probably will. The largest uncertainty is not competition but geopolitics.

**Margin of safety**: local PE 21.8× is at the top of the 2022-2025 year-end range (11.7-24.1×), so **the margin of safety is limited**. Three-scenario valuation (`financial_rigor.py`, 3 years, starting from TTM EPS NT$97.47):

| Scenario | EPS growth per year | Target PE | Target price (NT$) | vs 2,125 |
|------|-----------|--------|----------------|-----------|
| Bull | +25% | 22× | 4,188 | +97.1% |
| Base | +15% | 18× | 2,668 | +25.6% |
| Bear | −5% | 12× (year-end 2022 level) | 1,003 | −52.8% |

> Buffett: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." TSMC today is closer to the first.

#### 4.1.3 Munger view: risks and failure modes

**The 3 most likely failure paths**:
1. **Conflict or blockade in the Taiwan Strait**: a tail risk that no financial model can price. Overseas capacity (Arizona, Kumamoto, Dresden) is still a small share.
2. **A downturn in the AI capex cycle**: if OpenAI-type financing problems spread to more AI companies, leading-edge orders could fall in 2027-2028. In 2022-2023 TSMC's year-end PE fell from around 24× to 11.7×; that is one example of a cyclical de-rating.
3. **Customer diversion for geopolitical reasons**: US tariffs or "made in America" demands force customers to move some orders to Intel or Samsung.

**Value in the worst case**: EPS falls 5% a year and PE returns to 12× → about NT$1,003, −52.8% from the current price.

**Why smart people do not buy**: (1) geopolitical risk cannot be diversified away; (2) PE is already at the top of its historical range, so the entry price is not cheap; (3) gross margin is at a historical high, and overseas fabs will pull it down.

**Ethics / compliance / management risk**: no major issues found. The BIS rule of 2026-11-19 may delay some orders (analysts expect limited impact).

> Munger: "Invert, always invert." If TSMC fails, the most likely cause is in the Taiwan Strait, not in its financial statements.

#### 4.1.4 Li Lu view: position in a civilization-level trend

Is AI a "civilization-level paradigm shift"? Opinion: long-term growth in compute demand has fairly high certainty, but the 2026 investment pace includes some temporary overheating (debt-funded neoclouds, OpenAI's revenue gap). TSMC sits in the part of the chain that takes part in both cases.

Historical analogy: rail suppliers to the 19th-century railways — whichever railway company won, it had to buy rails; but when the railway investment bubble burst, the rail mills' orders also fell off a cliff.

Endgame in 10-20 years: leading-edge manufacturing will probably stay an oligopoly of 1-2 players, and TSMC will be one of them. Winner-takes-most is strong, but so is the risk of political fragmentation.

> Li Lu: "Investing is investing in the future." TSMC's future moves with AI compute demand and against geopolitical risk.

#### 4.1.5 Overall rating

```
Rating: ★★★★
Position type: Core
Buy range: build 1/2 at the current price; complete the position when local PE returns to 18-19×
           (about NT$1,750-1,850, a pullback of 13-18%)
Suggested weight: 50-60% of the theme allocation
Key monitoring indicators: monthly revenue YoY growth (negative for 2 months in a row = alert);
           gross margin below 55%; capex guidance cut; Taiwan Strait and US tariff policy
```

---

### 4.2 Alphabet (GOOGL.US)

#### 4.2.1 Duan Yongping view: the nature of the business

In one line: **Alphabet is "a toll gate on information distribution + a landlord of AI compute"**. The first earns money from Search and YouTube ads; the second from Google Cloud renting out TPUs/GPUs and Gemini models.

Is it a good business? Advertising is: asset-light, high-margin, strong network effects. Cloud is becoming a good business: its operating margin rose from 23.7% to 36.2%. But together they need about US$200 bn of capex in 2026, and Q3 free cash flow was −US$9.1 bn — the "good business" is becoming more asset-heavy.

*Benfen*: organizing information with technology. In-house TPU and Gemini are extensions within this. The management risk is "doing everything": Waymo and Other Bets have lost money for a long time.

Where the durability comes from: the default entry point on Android/Chrome + user data + the cost advantage of in-house chips.

> Duan Yongping: "Don't do what you don't understand." The hardest part of Alphabet to understand is how much "toll" Search can still collect in the AI era.

#### 4.2.2 Buffett view: depth of the moat

| Moat | Strength | Evidence |
|-------|------|---------|
| Brand / pricing power | ★★★★ | Strong pricing power in search ads, but search ads missed expectations in Q3 2026 |
| Switching costs | ★★★★ | Google Workspace and Cloud enterprise customers; backlog US$561 bn |
| Network effects | ★★★★★ | Two-sided networks in Search, YouTube, Android |
| Economies of scale | ★★★★★ | In-house TPU + data center scale; Cloud operating margin 36.2% |
| Technology / licence barrier | ★★★★ | Gemini models + in-house TPU (model leadership changes fast, so the author gives 4 stars) |

Will the moat still be there in 10 years? Cloud and TPU: probably yes. Search: uncertain — this is the key variable in Alphabet's valuation.

**Margin of safety**: the GAAP PE of 14.8× is an illusion (it includes US$130.7 bn of pre-tax non-operating gains). Core PE is about 26.7× and forward PE about 19×. **The margin of safety at today's price is limited**.

Three-scenario valuation (3 years, starting from core EPS of US$10.60, an **estimate**):

| Scenario | EPS growth per year | Target PE | Target price (US$) | vs 282.49 |
|------|-----------|--------|--------------|------------|
| Bull (cloud keeps doubling, search stable) | +25% | 25× | 517.6 | +83.2% |
| Base | +15% | 20× | 322.4 | +14.1% |
| Bear (clear loss of search share) | 0% | 14× | 148.4 | −47.5% |

Note: the table does not include the value of Alphabet's listed and unlisted equity holdings (the source of the large fair-value gains in H1 2026). This value is positive but is not quantified in this report; it is unaccounted-for potential upside.

> Buffett: "Price is what you pay; value is what you get." On GAAP PE you think you pay 15×; in fact you pay about 27× operating earnings.

#### 4.2.3 Munger view: risks and failure modes

**The 3 most likely failure paths**:
1. **Search diversion**: users move from "search → click an ad" to "ask an AI assistant directly"; ad clicks fall and AI answers monetize at a lower rate.
2. **Capex becomes a sunk cost**: if AI cloud demand slows in 2027-2028, hundreds of billions of dollars of 2026-2027 capex become a depreciation burden and push margins down.
3. **Antitrust remedies**: default-search agreements or Chrome/Android bundling are broken up, weakening the distribution advantage.

**Value in the worst case**: core EPS flat for 3 years at 14× PE → about US$148, −47.5%.

**Why smart people do not buy**: (1) core PE is not cheap; (2) free cash flow is near zero, which squeezes the funding for buybacks and dividends; (3) the endgame of Search cannot be judged from data.

**Management risk**: no ethical issues found. Capital allocation discipline is questionable: capex is growing much faster than revenue.

> Munger: "All I want to know is where I'm going to die, so I'll never go there." Alphabet's place to die is search ad prices and click volumes falling together.

#### 4.2.4 Li Lu view: position in a civilization-level trend

AI's change to how people get information is civilization-level, like the move from libraries to search engines. What is special about Alphabet is that it is both the disrupted (Search) and one of the disruptors (Gemini, TPU).

Historical analogy: in the shift from mainframes to PCs, IBM's hardware was disrupted, but its move into services and software partly succeeded. Alphabet's outcome will probably fall between "Kodak" and "Microsoft's cloud transition"; the data are not yet enough to say where.

Endgame in 10-20 years: probably only 3-4 vertically integrated cloud + model + chip players will remain, and Alphabet has a fairly high chance of being one. Search advertising may have peaked in scale.

> Li Lu: "Real investing is investing in businesses that keep creating value as civilization advances." Alphabet's question is not whether it will create value, but whether the new business will eat the value of the old one.

#### 4.2.5 Overall rating

```
Rating: ★★★
Position type: Satellite
Buy range: be patient — build the main position when core PE returns to about 22×
           (about US$233, a pullback of about 17%); build at most 1/3 at the current price
Suggested weight: 25-35% of the theme allocation
Key monitoring indicators: Search and YouTube ad revenue YoY growth (< 5% for 2 quarters in a row = alert);
           Cloud growth and operating margin; quarterly free cash flow; 2027 capex guidance
```

---

### 4.3 NVIDIA (NVDA.US)

#### 4.3.1 Duan Yongping view: the nature of the business

In one line: **NVIDIA does not sell chips; it sells the "standard system" for AI computing** — GPUs, interconnect, networking and software in one package. Customers buy "the fastest way to get running".

Is it a good business? The data say it is an excellent one: gross margin guidance 71-72%, capex only a low single-digit share of revenue (TTM capex about US$7.4 bn), ROE about 113%.

*Benfen*: this is where the problem is. The board is investigating the CEO's relationship with a former Megaspeed executive and whether export-control rules were broken. The CEO resigned and came back less than two weeks later. The company disclosed a material weakness in internal control over financial reporting. For Duan Yongping, *benfen* starts with management integrity. Until the investigation concludes, this item cannot get a positive judgment.

Where the durability comes from: the CUDA ecosystem and a one-generation-per-year product cadence. But custom chips (TPU, XPU) are gaining share inside the big customers, which makes durability weaker than in the last three years.

> Duan Yongping: "Buying a stock is buying a company; buying a company is buying its people." There is no doubt about NVIDIA's "company"; there is now doubt about its "people".

#### 4.3.2 Buffett view: depth of the moat

| Moat | Strength | Evidence |
|-------|------|---------|
| Brand / pricing power | ★★★★★ | Gross margin guidance 71-72%; customers queue for supply |
| Switching costs | ★★★★★ | CUDA software stack, developer ecosystem |
| Network effects | ★★★★ | More developers and libraries make new developers more likely to pick CUDA |
| Economies of scale | ★★★★ | Priority on TSMC CoWoS capacity; but big customers' in-house chips are weakening the scale advantage |
| Technology / licence barrier | ★★★★ | Vera Rubin platform is shipping; export controls have taken the China market to zero (Q4 guidance excludes China data center compute) |

Will the moat still be there in 10 years? The ecosystem probably will, but share will fall. Broadcom's FY27 AI revenue target of US$125 bn shows that big customers are moving part of their purchases to custom chips.

**Margin of safety**: TTM PE 15.0× and forward 8.5×. Even if FY28 consensus EPS is cut by 40%, forward PE is only about 14×. **On price, the margin of safety is the largest of the 10 companies**. But this margin covers only "business risk", not "governance and legal risk".

Three-scenario valuation (3 years, starting from TTM EPS of US$9.43):

| Scenario | EPS growth per year | Target PE | Target price (US$) | vs 141.22 |
|------|-----------|--------|--------------|------------|
| Bull (no major findings, AI spending continues) | +25% | 25× | 460.4 | +226.1% |
| Base | +5% | 15× | 163.7 | +16.0% |
| Bear (capex cycle turns down + fines/restrictions) | −25% | 8× | 31.8 | −77.5% |

The bear-case 8× PE follows how memory companies are valued at a cycle peak (SK Hynix TTM PE 4.6×, Micron 7.2×): once the market sees NVIDIA as a cyclical, it will give it a cyclical multiple.

> Buffett: "Only when the tide goes out do you discover who's been swimming naked." NVIDIA's business is not swimming naked, but its governance is being tested.

#### 4.3.3 Munger view: risks and failure modes

**The 3 most likely failure paths**:
1. **The investigation confirms violations**: if export-control violations are proven, NVIDIA may face fines, limits on export licences, and the CEO leaving again.
2. **A break in the customer financing chain**: FY27Q3 revenue from "AI cloud, industrial and enterprise" customers was US$47.5 bn, +195% YoY, growing faster than hyperscaler customers (+71%). These customers depend more on outside financing; receivables doubling in 9 months is a signal to watch.
3. **Custom chips + price war**: in-house substitution at big customers + AMD's MI series push gross margin down from above 70%.

**Value in the worst case**: EPS falls 25% a year at 8× PE → about US$32, −77.5%. This case is not impossible: Cisco fell nearly 90% after the networking equipment bubble burst in 2000-2002.

**Why smart people do not buy**: (1) nobody knows what the investigation will find, so it goes in the "too hard" pile; (2) receivables and inventory are growing faster than revenue; (3) current profit may be a cycle peak, so a PE of 8.5× does not mean cheap.

**Ethics / compliance / management risk**: **high**. NVIDIA is the only one of the 3 finalists with a clear management risk.

> Munger: "If you don't understand a person's incentives, you can't predict their behavior." The investigation's conclusion is the only public way to understand the motives of NVIDIA's management.

#### 4.3.4 Li Lu view: position in a civilization-level trend

AI compute demand is a long-term trend, and NVIDIA is the "standard setter" of this round. But in a technology revolution the standard setter is not always the long-term winner.

Historical analogy: in the 1990s Cisco set the standard for internet infrastructure. The internet did change civilization, and Cisco's revenue kept growing, but shareholders who bought in 2000 needed more than twenty years to break even — because the purchase price contained expectations that were too high. NVIDIA today is the opposite: the price contains expectations that are too low (8.5× forward PE), and the risk comes from events outside those expectations.

Endgame in 10-20 years: general-purpose GPUs + CUDA will probably stay the default for AI research and small and mid-sized customers, while big customers move more inference work to custom chips. Not winner-takes-all, but "one dominant player + many custom chips".

> Li Lu: "The biggest risk is not knowing what you don't know." NVIDIA's current risk is a "known unknown" — the investigation's conclusion.

#### 4.3.5 Overall rating

```
Rating: ★★★
Position type: Option
Buy range: build at most 1/3 at the current price; complete the position after the board investigation
           publishes its conclusion with no major violations; if violations are confirmed,
           re-evaluate instead of averaging down
Suggested weight: 5-15% of the theme allocation
Key monitoring indicators: board investigation conclusion; export-control investigations and fines;
           whether the material weakness is fixed; days sales outstanding (> 75 days = alert);
           data center revenue QoQ growth; financing at big customers (OpenAI, neoclouds)
```

---

## Layer 5: overall output

### 5.1 Final 3 portfolio table

| Company | Type | Rating | Suggested weight | Core logic | Key risks |
|------|------|-------|---------|---------|---------|
| TSMC (2330.TW / TSM) | Core | ★★★★ | 50-60% | Whoever wins in AI chips, the chips are made at TSMC; gross margin 65.8%, free cash flow NT$1,457.6 bn | Taiwan Strait geopolitics; AI capex cycle downturn; PE at the top of its historical range |
| Alphabet (GOOGL) | Satellite | ★★★ | 25-35% | Cloud +103%, in-house TPU, forward PE about 19× | Search diverted by AI; capex eating free cash flow; GAAP PE includes large non-operating gains |
| NVIDIA (NVDA) | Option | ★★★ | 5-15% | Forward PE 8.5×, business still accelerating (Q4 guidance US$130 bn) | Board and government investigations; material weakness in internal controls; customer financing chain |

Illustration: at the midpoints, about TSMC 55% / Alphabet 32% / NVIDIA 13%, 100% in total. All three depend on AI capex, so the portfolio has no hedge against an industry-wide downturn.

**Backups and watch list**: Microsoft (backup for Alphabet); Lam Research (if an equipment company is added); the 7-company watch list is in 2.3.

### 5.2 Industry ETF alternatives

| ETF | Ticker | Assets | Expense ratio | vs 52-week high on 2026-12-18 | Notes |
|-----|------|------|------|---------------------|------|
| VanEck Semiconductor ETF | SMH | US$60.1 bn | 0.35% | −29.6% | Heavy in NVIDIA, TSMC, Broadcom; TTM PE 30.6× (Yahoo) |
| Global X Artificial Intelligence & Technology ETF | AIQ | US$9.1 bn | 0.68% | −15.6% | Covers chips + cloud + applications, more diversified; TTM PE 20.8× (Yahoo) |
| E Fund CSI AI Theme ETF | 159819.SZ | Not obtained | Not obtained | −38.0% | China A-share AI value chain. Layer 2 of this report dropped every A-share AI company, so buying this ETF means buying the dropped group; use caution |

Source: Yahoo Finance (assets, expense ratios and PE are Yahoo's figures and were not checked against the issuers' websites).

### 5.3 Where the industry stands

| Dimension | Data | Judgment |
|------|------|------|
| Valuation | Median PE of the 44 pool companies with TTM profit is 36.3×; but leaders' forward PEs have fallen sharply: NVIDIA 8.5, TSMC 14.2 (local), Alphabet about 19, Microsoft 18.6, Meta 20.0 | Leaders' valuations are near 5-year lows; small and mid-cap AI companies are still expensive |
| Price | Median of the 55 companies is −39.7% from the 52-week high; 43 are down > 20%, 27 down > 40%; ^SOX −30.3% | Already in a technical bear market |
| Flows and sentiment | Three concentrated sell-offs in December; Hang Seng entered a bear market in November; Bank of America said in July that semiconductors may bottom in Q1 2027 (as reported in the news) | Leaning negative. This report did not obtain systematic data on ETF creations/redemptions or northbound flows (insufficient data) |
| Fundamentals | NVIDIA Q4 guidance +12% QoQ; TSMC November revenue +63.5%; Broadcom FY27Q1 AI revenue guidance US$26.0 bn | Fundamentals still accelerating |
| Stage | — | **Late expansion**: fundamentals accelerating while share prices fall means the market is pricing in "slower future growth + financing risk" |

**Both sides**:
- The data show that leaders' earnings growth and falling valuations are happening at the same time. In past tech cycles this combination often appeared in mid-cycle corrections, not at cycle peaks.
- On the other hand, in 2000 networking equipment companies were still reporting record revenue one quarter before the bubble burst. Fundamental data lag; changes in the financing chain (OpenAI, Nscale) may lead the order data.

### 5.4 Information self-assessment

| Dimension | Grade | Notes |
|-----|------|-----|
| Completeness of company financial data | B | US: SEC XBRL; China A: Eastmoney — both reliable. Tencent (Hong Kong) has only half-yearly reporting; Yahoo quarterly data lag for some companies (e.g. NVIDIA needed manual SEC data) |
| Timeliness of valuation data | A | Prices and market caps are the 2026-12-18 close; consensus estimates are Yahoo's same-day snapshot |
| Industry structure judgment | B | AI revenue shares are the author's estimates; OpenAI and Nscale information comes from second-hand reports or paywalled headlines |
| Management information | C | The NVIDIA investigation has no conclusion yet; some details come from news reports and were not checked item by item against source documents |

### 5.5 Data points to update

**Estimates**:
- Each company's AI revenue share (Layer 1);
- PEG (based on Yahoo consensus);
- Alphabet core EPS of US$10.60 and core PE of 26.7× (at a 17% tax rate);
- NVIDIA days sales outstanding (51 → 64 days, quarter-end balance method);
- Kunlunxin valuation (broker estimates).

**To verify later**:
- The content of the BIS export-control rule of 2026-11-19 (seen only second-hand in reports on TSMC's monthly revenue; the original text was not found);
- OpenAI's share of Microsoft's RPO (not disclosed);
- Anthropic's pre-IPO quarterly financials (Yahoo basis; should be checked against the S-1 / first 10-Q);
- Whether full-year 2026 operating cash flow recovers at Zhongji Innolight and Eoptolink (this decides whether A-share optical module makers can pass Layer 2).

**Earnings and events to track**:

| Timing (expected) | Event | What to watch |
|-------------|------|-------|
| Around 2027-01-10 | TSMC December revenue | Whether Q4 reaches the US$52.3-54.3 bn guidance |
| Mid-January 2027 | TSMC Q4 2026 results and 2027 capex guidance | Gross margin; 2027 revenue growth guidance |
| Early February 2027 | Alphabet Q4 2026 results | Search ad growth; 2027 capex; free cash flow |
| Late February 2027 | NVIDIA FY27Q4 results | Whether revenue reaches US$130 bn; receivables; progress fixing internal controls |
| Unknown | NVIDIA board investigation conclusion | Whether there are major violations |
| Unknown | OpenAI financing | Whether the US$20 bn round closes |

### 5.6 Sources

**Company filings and announcements (primary)**
- SEC EDGAR XBRL companyfacts: NVIDIA (CIK 1045810), Alphabet (CIK 1652044), Micron (CIK 723125)
- NVIDIA FY27Q3 10-Q: https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000101/nvda-20261025.htm
- NVIDIA NT 10-Q: https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000095/q3fy27nt10-q.htm
- NVIDIA FY27Q3 results press release: https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/
- TSMC November 2026 revenue report: https://pr.tsmc.com/english/news/3361 ; SEC 6-K: https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000870/tsm-revenue20261210.htm
- Broadcom FY26Q4 8-K: https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm
- Eastmoney F10 key financial indicators (20 China A-share companies, Q3 2026 reports); Tencent quotes qt.gtimg.cn

**Prices, financial time series and consensus estimates**
- Yahoo Finance (yfinance 1.x API): prices, market caps, quarterly/annual statements and consensus estimates for 98 companies; FX rates
- stockanalysis.com: SK Hynix and Samsung Electronics ROE, P/B and P/TBV for 2021-2025

**News reports**
- CNBC: Nvidia delays 10-Q (2026-12-04) https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html ; Nvidia files delayed 10-Q (2026-12-09) https://www.cnbc.com/2026/12/09/nvidia-files-delayed-10-q-after-jensen-huang-return.html
- CFO Dive: https://www.cfodive.com/news/nvidia-discloses-material-weaknesses-delays-10-q-Jensen-Huang/876614/
- Yahoo Finance: NY attorney general probing Nvidia https://finance.yahoo.com/markets/stocks/articles/ny-attorney-general-probing-nvidia-181649844.html
- TechCrunch: https://techcrunch.com/2026/11/25/the-questions-jensen-huang-and-nvidia-will-still-have-to-answer-about-megaspeed/
- CNBC: What is Megaspeed https://www.cnbc.com/2026/11/09/megaspeed-nvidia-jensen-huang-alice-huang.html
- TNW: OpenAI revenue 20% below target https://thenextweb.com/news/openai-revenue-target-wsj-ai-stocks-fall ; City AM https://www.cityam.com/openai-fails-to-hit-growth-targets-ahead-of-ipo/
- valueaddvc: AI Stocks Sell-Off Dec 4 https://valueaddvc.com/blog/ai-stocks-sell-off-december-4-2026-nvidia-cerebras-coreweave-what-happened
- GuruFocus: Nscale delays data center https://www.gurufocus.com/news/9251666/nvidia-nvda-leads-ai-stock-selloff-as-nscale-delays-data-center
- 9to5Google / FourWeekMBA / investingLive: Alphabet Q3 2026 https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/ ; https://investinglive.com/stocks/alphabet-q3-google-cloud-revenue-jumps-103-but-search-and-ad-sales-miss-forecasts/
- Zacks / Redmond Magazine: Microsoft FY27Q1 https://redmondmag.com/articles/2026/10/30/microsoft-revenue-jumps-as-azure-and-ai-demand--fuel-growth.aspx
- 24/7 Wall St.: Meta Q3 2026 https://247wallst.com/investing/2026/10/22/meta-falls-3-as-higher-ai-spending-outlook-overshadows-earnings-beat/
- stockanalysis / cryptobriefing: Broadcom Q4 FY2026 https://stockanalysis.com/news/avgo-q4-fy2026-earnings-beat/
- Focus Taiwan: TSMC November revenue https://focustaiwan.tw/business/202612100011
- Longbridge / Startup Fortune: Tencent Q3 2026 https://longbridge.com/en/topics/45171574 ; https://startupfortune.com/tencent-stock-falls-7-as-gaming-fears-and-an-ai-rotation-hammer-china-tech/
- NewsLantern / Forbes: semiconductor bear market, July 2026 https://newslantern.com/news/7487/2026-07-17/semiconductor-stocks-fall-into-bear-market-as-investors-demand-proof ; https://www.forbes.com/sites/petercohan/2026/07/08/intel-stock-down-21-inside-the-july-2026-semiconductor-selloff/
- Forbes / CNN: Anthropic IPO https://www.forbes.com/sites/fionariley/2026/11/19/anthropic-ipo-live-nasdaq-futures-jump-as-record-stock-debut-could-open-25-higher/
- 36Kr / Wallstreetcn: Kunlunxin https://www.36kr.com/p/3601146192200455 ; https://wallstreetcn.com/articles/3760784

---

## Layer 6 (add-on): cyclical-mode re-screen of the memory sub-industry

### 6.1 Why it is on

See 2.4. Memory companies look very cheap in the standard channel (SK Hynix TTM PE 4.6×, Samsung 6.1×, Micron 7.2×) because their profits are at the highest level on record. The cyclical channel corrects for this with normalized PE (P/B ÷ 10-year average ROE): at the trough it corrects a PE that is too high, and at the peak it corrects a PE that is too low.

### 6.2 C0 gate: cyclical or structural

There is no decline in demand now. Memory demand is driven by AI servers (HBM, high-capacity DRAM, enterprise SSDs), which is structural growth; past downturns (2019, 2023) were caused by capacity expansion and inventory cycles, which is cyclical. **C0 passes**.

### 6.3 C1-C5 screen results

| Company | C0 | Normalized PE | P/TBV | 10-year ROE (years) | Debt ratio | Scale rank | Five results | Keep/Drop | Reason |
|------|----|---------|-------|----------------|-------|---------|------|------|---------|
| Micron (MU) | ✓ | **20.5 ✗** | **4.99 ✗** | 24.2%, 1 loss year (10 years) △ | 30.6% ✓ | DRAM top 3 ✓ | ✗✗△✓✓ | Drop | P/B of 4.95× is far above the price discipline for cyclicals |
| SK Hynix (000660.KS) | ✓ | **17.6 ✗** (5-year basis) | **2.86 ✗** | 16.0%, 1 loss year (5 years; 2016-2020 not obtained) △ | 21% ✓ | DRAM top 2 ✓ | ✗✗△✓✓ | Drop | P/TBV 2.86× > 2.5 |
| Samsung Electronics (005930.KS) | ✓ | **17.2 ✗** (5-year basis) | 1.97 △ | 10.9% (5 years) △ | 22% ✓ | No. 1 in memory ✓ | ✗△△✓✓ | Drop | Normalized PE 17.2× |
| GigaDevice (603986.SH) | ✓ | **20.2 ✗** (5-year basis) | About 2.1 △ (estimate) | 10.2% (5 years) △ | 12% ✓ | NOR Flash top 3 ✓ | ✗△△✓✓ | Drop | Normalized PE 20.2× |

**Calculation notes**:
- Micron: ROE for FY2017-FY2026 was 33.2%, 55.5%, 18.5%, 7.2%, 14.1%, 18.5%, −12.4%, 1.7%, 17.2%, 88.3% (SEC XBRL, net income ÷ average shareholders' equity); average 24.2%. P/B = market cap US$911.7 bn ÷ shareholders' equity on 2026-12-03 of US$184.20 bn = 4.95×. After deducting goodwill of US$1.15 bn and intangibles of US$0.47 bn, P/TBV is 4.99×.
- SK Hynix, Samsung: 2021-2025 ROE and current P/B and P/TBV come from stockanalysis.com. Data for 2016-2020 were not obtained. **Robustness check**: for SK Hynix to reach a normalized PE of 9.5×, its 10-year average ROE would need to be 29.7%, so the 2016-2020 average would need to be 43.4%. That is higher than every 2021-2025 year except the highest one (44.1% in 2025), so it is unlikely; and P/TBV fails on its own anyway. Samsung would need a 2016-2020 average ROE of 28.6%, while its highest single year in 2021-2025 was 16.9%. The missing years do not change the conclusion.
- GigaDevice: weighted ROE for 2021-2025 was 19.44%, 14.38%, 1.06%, 6.94%, 9.30% (Eastmoney); P/B 2.06× (Tencent quotes).

### 6.4 Conclusion: no finalist from the cyclical channel

All four fail C1 (normalized PE), and Micron and SK Hynix also fail C2 (P/TBV). **The cyclical channel has no finalist; none is forced in**.

**What this layer corrects in the standard channel**: in round 1 the standard channel kept Micron, Samsung and SK Hynix (all 5 passed); they were dropped only when the moat bar rose to ★★★★. Without the higher moat bar, these three would have entered the detailed analysis on "low PE + high ROE" — but the cyclical channel shows that on normalized earnings they trade at 17-21×, which is not cheap.

**Counter-argument**: if AI turns memory demand from cyclical to structural (long-term HBM contracts, custom products), the historical 10-year average ROE will understate future normalized earnings, and the cyclical channel's conclusion will be too conservative. There are not enough data to test this now (prices and terms of long-term HBM contracts are not publicly disclosed).

### 6.5 Two-channel portfolio table (C.5.1)

| Company | Channel | Type | Rating | Suggested weight | Core logic | Key risks |
|------|------|------|-------|---------|---------|---------|
| TSMC | Quality | Core | ★★★★ | 50-60% | See 5.1 | See 5.1 |
| Alphabet | Quality | Satellite | ★★★ | 25-35% | See 5.1 | See 5.1 |
| NVIDIA | Quality | Option | ★★★ | 5-15% | See 5.1 | See 5.1 |
| — | Cyclical | — | — | 0% | No finalist from the cyclical channel | — |

### 6.6 Berkshire holdings note (C.5.2)

The cyclical channel has no finalist this time, and this report did not search Berkshire's 13F positions in the memory industry, so the note is omitted. Under the skill's rules the note does not affect any conclusion.

### 6.7 Memory-cycle monitoring signals (for a later re-evaluation)

- Valuation signal: any company's normalized PE falls below 11× (△), or P/TBV falls below 2.5×.
- Fundamental signal: DRAM/HBM contract prices turn negative QoQ; memory makers sharply raise capex guidance (historically a sign of a coming downturn).

---

## Appendix A: AI research bias self-check

| Bias | How it shows in this report | Handling |
|------|-------------|------|
| Large-cap bias | All 3 finalists are top-10 by market cap | Layer 2 uses one set of metrics; high-ROE companies outside the pool (Tokyo Electron, BESI, Disco, etc.) are listed in 1.3 for separate study |
| English-language bias | No Chinese company among the finalists | The 11 A-shares were checked one by one with Eastmoney Q3 reports; they were dropped on cash flow and valuation, with data for each |
| Story bias | Optical modules and domestic Chinese GPUs have big gains and high attention | Tested with the cash-flow metric; Zhongji Innolight, Eoptolink and Cambricon all fail |
| Present bias | The cash-flow metric may penalize companies in an expansion phase | Counter-argument written in 2.3 and listed in the data to update |
| Listed-company bias | — | 1.4 lists IPO candidates such as OpenAI and Kunlunxin |
| Earnings-quality bias | Low GAAP PE ≠ cheap | Alphabet's non-operating gains removed; memory companies run through the cyclical channel |
| Conflict of interest | The author is a model developed by Anthropic, and Anthropic is in the scan pool | Disclosed at the start of the report; Anthropic was treated only with the common metrics and received no other evaluation |

## Appendix B: cross-validation of key data

| Data | Source 1 | Source 2 | Difference |
|------|-------|-------|------|
| TSMC market cap (Taiwan shares) | 2,125 × 25.932 bn shares = NT$55.11 tn (`financial_rigor.py`) | Yahoo NT$55.11 tn | 0.00% |
| Alphabet market cap | 282.49 × 12.294 bn shares = US$3.47 tn (tool) | Yahoo US$3.47 tn | 0.00% |
| NVIDIA market cap | 141.22 × 24.00 bn shares = US$3.39 tn (tool) | Yahoo US$3.39 tn | 0.00% |
| Zhongji Innolight market cap | Yahoo RMB 529.86 bn | Tencent quotes RMB 529.86 bn | 0.0% |
| GigaDevice market cap | Yahoo RMB 157.98 bn | Tencent quotes RMB 158.48 bn | 0.3% |
| NVIDIA FY27Q3 revenue | SEC XBRL US$115.844 bn | NVIDIA press release US$115.8 bn | 0.0% |
| NVIDIA FY27Q3 net income | SEC XBRL US$65.287 bn | News reports US$65.3 bn | 0.0% |
| TSMC November revenue | TSMC IR NT$561.91 bn | SEC 6-K and Focus Taiwan, same value | 0.0% |
| Alphabet Q3 2026 revenue | SEC XBRL US$127.577 bn | News reports US$127.6 bn | 0.0% |
| Broadcom FY26Q4 revenue | Yahoo US$35.44 bn | 8-K / news reports US$35.4 bn | 0.0% |
| Micron FY26 net income | SEC XBRL US$84.969 bn | Yahoo (TTM ROE of 88% is consistent) | — |

## Data audit record

**First check (pre-publication self-check)**: while collecting data for the audit sample, Yahoo Finance quarterly statements were found to be one quarter behind for 11 companies (NVIDIA and the 10 listed in 2.1). Layer 2 was recalculated with SEC XBRL or Yahoo's aggregated TTM data, and the affected conclusions were corrected: Amazon entered Layer 3 (new section 3.10), Marvell was dropped in round 1, and the PE and cash-flow figures for Broadcom, Applied Materials and Micron were updated.

**Formal audit (after the fixes)**: `python3 tools/report_audit.py extract` sampled 30 of the 496 data points in the Chinese original at random (15%); `verdict` gave **30/30 pass — approved for release**.

| Category | Count | Notes |
|------|------|------|
| Second source, both sources agree | 5 | Micron cash flow / net income (SEC + Yahoo), AMAT cash flow / net income (SEC + Yahoo), Advantest PE, Naura PE (Tencent quotes + Yahoo), GigaDevice debt ratio (Eastmoney + Yahoo) |
| Checked against one external source | 14 | Yahoo aggregate fields, Eastmoney, second-hand news reports (OpenAI, Kunlunxin valuation, etc.) |
| Scenario assumptions / position settings | 3 | Not external data |
| Table-parsing artefacts | 5 | Years, star ratings, section numbers, rankings; confirmed by hand |
| Recalculated (same source) | 3 | PEG, ETF drawdowns |

**Note**: integers and two-decimal values were compared after rounding to the report's precision (e.g. Arm's debt ratio of 20.38% is recorded as 20%). Second-hand news data (OpenAI revenue and valuation, Kunlunxin valuation) could be checked only against the reporting source, not against original documents. The audit was run on the Chinese original; this English version uses the same figures.
