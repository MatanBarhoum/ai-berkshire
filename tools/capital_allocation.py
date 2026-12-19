#!/usr/bin/env python3
"""Capital Allocation & Owner Earnings Toolkit for AI Berkshire.

Command-line toolkit for Buffett-style Owner Earnings, 5-10 year Capital
Allocation Waterfalls, Buffett's $1 Test & Incremental ROIC (ROIIC),
Buyback Quality & Anti-Dilution Audits (net of SBC), and Release Audits.

All financial math uses exact Python decimal.Decimal (prec=28, ROUND_HALF_EVEN)
to avoid floating-point drift. Zero external dependencies — Python >= 3.7 stdlib only.

Usage:
    python3 tools/capital_allocation.py owner-earnings \\
        --net-income 100 --da 12 --maint-capex 10 --total-capex 18 \\
        --ocf 118 --sbc 8 --market-cap 1500 --rf 0.045 --hurdle 0.10 --currency USD --unit B

    python3 tools/capital_allocation.py waterfall \\
        --data '[{"year":2021,"ocf":100,"capex":15,"acquisitions":5,"buybacks":40,"dividends":15,"sbc":8}]' \\
        --currency USD --unit B

    python3 tools/capital_allocation.py dollar-test \\
        --years 5 --start-mcap 1000 --end-mcap 1800 \\
        --start-earnings 60 --end-earnings 95 \\
        --cum-net-income 380 --cum-dividends 60 --cum-buybacks 120 --cum-sbc 25 \\
        --start-invested-capital 400 --end-invested-capital 620 \\
        --start-nopat 65 --end-nopat 105 --currency USD --unit B

    python3 tools/capital_allocation.py buyback-audit \\
        --data '[{"year":2021,"buybacks":50,"sbc":10,"shares_start":10.0,"shares_end":9.6,"avg_price":125,"avg_pe":22}]' \\
        --current-price 180 --currency USD --unit B

    python3 tools/capital_allocation.py audit \\
        --years 5 --currency USD --maint-capex 10 --total-capex 18 --da 12 \\
        --sbc-mode ocf-deducted --cash-split-verified
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from decimal import Context, Decimal, InvalidOperation, ROUND_HALF_EVEN

# ---------------------------------------------------------------------------
# Exact Decimal Engine (matches tools/financial_rigor.py conventions)
# ---------------------------------------------------------------------------

_CTX = Context(prec=28, rounding=ROUND_HALF_EVEN)
_ZERO = Decimal("0")
_ONE = Decimal("1")
_HUNDRED = Decimal("100")


def exact(value) -> Decimal:
    """Convert any numeric or numeric string to exact Decimal without float traps."""
    if isinstance(value, Decimal):
        return value
    if value is None:
        raise ValueError("Numeric value cannot be None")
    if isinstance(value, bool):
        raise ValueError("Boolean is not a valid numeric value")
    try:
        d = Decimal(str(value).strip())
    except InvalidOperation as exc:
        raise ValueError(f"Invalid numeric value: {value!r}") from exc
    if not d.is_finite():
        raise ValueError(f"Non-finite numeric value: {value!r}")
    return d


def _div(a: Decimal, b: Decimal) -> Decimal:
    if b == _ZERO:
        raise ZeroDivisionError("Division by zero")
    return _CTX.divide(a, b)


def _mul(a: Decimal, b: Decimal) -> Decimal:
    return _CTX.multiply(a, b)


def _add(a: Decimal, b: Decimal) -> Decimal:
    return _CTX.add(a, b)


def _sub(a: Decimal, b: Decimal) -> Decimal:
    return _CTX.subtract(a, b)


def _pow(base: Decimal, exp: Decimal) -> Decimal:
    if base < _ZERO and exp != exp.to_integral_value():
        raise ValueError("Negative base with non-integer exponent")
    if base == _ZERO and exp <= _ZERO:
        raise ZeroDivisionError("Zero base with non-positive exponent")
    return _CTX.power(base, exp)


def _cagr(start: Decimal, end: Decimal, years: int) -> Decimal | None:
    """Compute exact Decimal CAGR = (end / start)^(1/years) - 1, or None if invalid."""
    if years <= 0 or start <= _ZERO or end <= _ZERO:
        return None
    ratio = _div(end, start)
    inv_n = _div(_ONE, exact(years))
    return _sub(_pow(ratio, inv_n), _ONE)


def _fmt_amt(d: Decimal, currency: str = "", unit: str = "") -> str:
    """Format a monetary amount consistently with optional currency and unit."""
    prefix = f"{currency} " if currency else ""
    suffix = f"{unit}" if unit else ""
    return f"{prefix}{d:,.2f}{suffix}"


def _fmt_pct(d: Decimal, signed: bool = False) -> str:
    pct = _mul(d, _HUNDRED)
    return f"{pct:+.2f}%" if signed else f"{pct:.2f}%"


def _fmt_mult(d: Decimal) -> str:
    return f"{d:.2f}x"


def _force_utf8_stdio() -> None:
    """Force UTF-8 on stdout/stderr so emoji status markers survive GBK consoles."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _load_json_arg(raw: str):
    """Load JSON either directly from a string or from @filepath."""
    raw = raw.strip()
    if raw.startswith("@"):
        with open(raw[1:], encoding="utf-8") as fh:
            return json.load(fh)
    return json.loads(raw)


# ---------------------------------------------------------------------------
# 1. Buffett's 1986 Owner Earnings & Napkin-Math Obviousness Check
# ---------------------------------------------------------------------------

def owner_earnings_analysis(
    net_income,
    da,
    maint_capex,
    market_cap,
    *,
    other_non_cash=0,
    working_cap_drain=0,
    ocf=None,
    sbc=0,
    total_capex=None,
    net_debt=0,
    rf=0.045,
    hurdle=0.10,
    est_growth=None,
    currency="",
    unit="",
    json_out=False,
) -> dict:
    """Compute Buffett's 1986 Owner Earnings with GAAP/OCF reconciliation and napkin math.

    Accounting discipline:
    - Method A (Buffett 1986 formula, starting from GAAP Net Income):
        Owner Earnings_A = Net Income + D&A + Other Non-Cash (EXCLUDING SBC!)
                           - Maintenance CapEx - Structural Working Capital Drain
      Because GAAP Net Income ALREADY deducts SBC, SBC is NOT subtracted again
      and MUST NOT be added back in other_non_cash.
    - Method B (Cash-flow reconciliation, starting from GAAP OCF):
        Reported FCF   = OCF - Total CapEx
        True FCF exSBC = OCF - SBC - Total CapEx
        Owner Earnings_B = OCF - SBC - Maintenance CapEx
      Note: Growth CapEx = Total CapEx - Maintenance CapEx.
      Comparing Method A and Method B exposes working-capital distortions,
      deferred-tax boosts, or non-operating accounting gains.
    """
    ni = exact(net_income)
    da_d = exact(da)
    onc = exact(other_non_cash)
    wc = exact(working_cap_drain)
    m_capex = exact(maint_capex)
    mcap = exact(market_cap)
    sbc_d = exact(sbc)
    nd = exact(net_debt)
    rf_d = exact(rf)
    hurdle_d = exact(hurdle)

    if mcap <= _ZERO:
        raise ValueError("market_cap must be positive")
    if m_capex < _ZERO:
        raise ValueError("maint_capex must be non-negative (pass positive cash outflow magnitude)")
    if sbc_d < _ZERO:
        raise ValueError("sbc must be non-negative")

    t_capex = exact(total_capex) if total_capex is not None else m_capex
    if t_capex < m_capex:
        raise ValueError(
            f"total_capex ({t_capex}) cannot be less than maint_capex ({m_capex})"
        )
    growth_capex = _sub(t_capex, m_capex)

    # Method A: Buffett 1986 formula from GAAP Net Income (SBC already deducted in NI)
    oe_a = _sub(_sub(_add(_add(ni, da_d), onc), m_capex), wc)

    # Method B: Cash-flow reconciliation from OCF (deducting SBC because OCF adds it back)
    oe_b = None
    reported_fcf = None
    true_fcf = None
    reconciliation_gap = None
    reconciliation_gap_pct = None
    if ocf is not None:
        ocf_d = exact(ocf)
        reported_fcf = _sub(ocf_d, t_capex)
        true_fcf = _sub(_sub(ocf_d, sbc_d), t_capex)
        oe_b = _sub(_sub(ocf_d, sbc_d), m_capex)
        reconciliation_gap = _sub(oe_b, oe_a)
        if oe_a != _ZERO:
            reconciliation_gap_pct = _div(reconciliation_gap.copy_abs(), oe_a.copy_abs())

    # Conservative anchor for napkin math: if both A and B exist, use the lower one
    # so working-capital windfalls or non-cash gains never flatter the yield.
    primary_oe = oe_a if oe_b is None else min(oe_a, oe_b)
    primary_label = (
        "Method A (NI-based)"
        if oe_b is None
        else ("Conservative min(Method A, Method B)" if oe_a != oe_b else "Method A = Method B")
    )

    ev = _add(mcap, nd)
    oe_yield_mcap = _div(primary_oe, mcap)
    oe_yield_ev = _div(primary_oe, ev) if ev > _ZERO else None
    oe_multiple = _div(mcap, primary_oe) if primary_oe > _ZERO else None
    spread_vs_rf = _sub(oe_yield_mcap, rf_d)
    required_growth = max(_ZERO, _sub(hurdle_d, oe_yield_mcap))

    implied_return = None
    est_g_d = None
    if est_growth is not None:
        est_g_d = exact(est_growth)
        implied_return = _add(oe_yield_mcap, est_g_d)

    # Napkin-Math Obviousness Classification (Buffett "one-foot hurdle")
    # - Fat pitch: Owner Earnings Yield alone >= hurdle OR >= rf + 4pp with modest (<3%) growth needed
    # - Fair / Reinvestment-dependent: Yield >= rf (positive spread) and required growth <= 6%
    # - Spreadsheet required: Yield < rf or requires > 6% perpetual growth just to hit hurdle
    warnings_list = []
    if da_d > _ZERO and m_capex < _mul(Decimal("0.5"), da_d):
        warnings_list.append(
            f"Maintenance CapEx ({m_capex}) < 50% of D&A ({da_d}); verify Owner Earnings is not overstated."
        )
    if reconciliation_gap_pct is not None and reconciliation_gap_pct > Decimal("0.15"):
        warnings_list.append(
            f"Method A vs Method B gap is {_fmt_pct(reconciliation_gap_pct)} (>15%); investigate working-capital swings, deferred taxes, or non-operating items."
        )
    if primary_oe <= _ZERO:
        obviousness = "FAIL — NEGATIVE OR ZERO OWNER EARNINGS"
    elif oe_yield_mcap >= hurdle_d or (
        spread_vs_rf >= Decimal("0.04") and required_growth <= Decimal("0.03")
    ):
        obviousness = "FAT PITCH — PASSES NAPKIN MATH (NO SPREADSHEET NEEDED)"
    elif oe_yield_mcap >= rf_d and required_growth <= Decimal("0.06"):
        obviousness = "FAIR / REINVESTMENT-DEPENDENT — NEEDS HIGH-ROIIC GROWTH"
    else:
        obviousness = "SPREADSHEET REQUIRED — NO OBVIOUS MARGIN OF SAFETY ON CURRENT OWNER EARNINGS"

    result = {
        "currency": currency,
        "unit": unit,
        "method_a_owner_earnings": str(oe_a),
        "method_b_owner_earnings": str(oe_b) if oe_b is not None else None,
        "primary_owner_earnings": str(primary_oe),
        "primary_basis": primary_label,
        "reported_fcf": str(reported_fcf) if reported_fcf is not None else None,
        "true_fcf_ex_sbc": str(true_fcf) if true_fcf is not None else None,
        "growth_capex": str(growth_capex),
        "reconciliation_gap": str(reconciliation_gap) if reconciliation_gap is not None else None,
        "reconciliation_gap_pct": str(reconciliation_gap_pct) if reconciliation_gap_pct is not None else None,
        "market_cap": str(mcap),
        "enterprise_value": str(ev),
        "owner_earnings_yield_mcap": str(oe_yield_mcap),
        "owner_earnings_yield_ev": str(oe_yield_ev) if oe_yield_ev is not None else None,
        "price_to_owner_earnings": str(oe_multiple) if oe_multiple is not None else None,
        "rf": str(rf_d),
        "hurdle": str(hurdle_d),
        "spread_vs_rf": str(spread_vs_rf),
        "required_growth_for_hurdle": str(required_growth),
        "est_growth": str(est_g_d) if est_g_d is not None else None,
        "implied_return_no_multiple_change": str(implied_return) if implied_return is not None else None,
        "obviousness_verdict": obviousness,
        "warnings": warnings_list,
    }

    if json_out:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return result

    print("=" * 68)
    print("Buffett Owner Earnings & Napkin-Math Test (Exact Decimal)")
    print("=" * 68)
    print("  [Method A — Buffett 1986 Formula from GAAP Net Income]")
    print(f"    GAAP Net Income (SBC already deducted): {_fmt_amt(ni, currency, unit)}")
    print(f"    + D&A:                                  {_fmt_amt(da_d, currency, unit)}")
    if onc != _ZERO:
        print(f"    + Other Non-Cash (ex-SBC):              {_fmt_amt(onc, currency, unit)}")
    print(f"    - Maintenance CapEx:                    {_fmt_amt(m_capex, currency, unit)}")
    if wc != _ZERO:
        print(f"    - Structural Working Capital Drain:     {_fmt_amt(wc, currency, unit)}")
    print(f"    = Owner Earnings (Method A):            {_fmt_amt(oe_a, currency, unit)}")
    print()

    if oe_b is not None:
        print("  [Method B — Cash-Flow Reconciliation from OCF (Net of SBC)]")
        print(f"    Operating Cash Flow (OCF):              {_fmt_amt(exact(ocf), currency, unit)}")
        print(f"    - Stock-Based Compensation (SBC):       {_fmt_amt(sbc_d, currency, unit)}")
        print(f"    - Total CapEx:                          {_fmt_amt(t_capex, currency, unit)}")
        print(f"      (Maintenance: {_fmt_amt(m_capex, currency, unit)} | Growth: {_fmt_amt(growth_capex, currency, unit)})")
        print(f"    = Reported FCF (OCF - Total CapEx):     {_fmt_amt(reported_fcf, currency, unit)}")
        print(f"    = True FCF ex-SBC:                      {_fmt_amt(true_fcf, currency, unit)}")
        print(f"    = Owner Earnings (Method B, +Growth):   {_fmt_amt(oe_b, currency, unit)}")
        gap_pct_txt = f" ({_fmt_pct(reconciliation_gap_pct)})" if reconciliation_gap_pct is not None else ""
        print(f"    Reconciliation Gap (B - A):             {_fmt_amt(reconciliation_gap, currency, unit)}{gap_pct_txt}")
        print()

    print("  [Napkin-Math Valuation & Hurdle Check]")
    print(f"    Conservative Owner Earnings Basis:      {_fmt_amt(primary_oe, currency, unit)} [{primary_label}]")
    print(f"    Market Cap / Enterprise Value:          {_fmt_amt(mcap, currency, unit)} / {_fmt_amt(ev, currency, unit)}")
    print(f"    Owner Earnings Yield (on Market Cap):   {_fmt_pct(oe_yield_mcap)}")
    if oe_yield_ev is not None:
        print(f"    Owner Earnings Yield (on EV):           {_fmt_pct(oe_yield_ev)}")
    if oe_multiple is not None:
        print(f"    Price / Owner Earnings:                 {_fmt_mult(oe_multiple)}")
    print(f"    Risk-Free Rate (rf) / Target Hurdle:    {_fmt_pct(rf_d)} / {_fmt_pct(hurdle_d)}")
    print(f"    Spread vs. Risk-Free Rate:              {_fmt_pct(spread_vs_rf, signed=True)}")
    print(f"    Growth Needed to Hit Hurdle (no re-rate): {_fmt_pct(required_growth)}")
    if implied_return is not None:
        print(f"    Napkin Return (Yield + Est. Growth {_fmt_pct(est_g_d)}): {_fmt_pct(implied_return)}")
    print()
    print(f"  Verdict: {obviousness}")
    for w in warnings_list:
        print(f"  ⚠️  {w}")
    print("\n  ✅ Calculated with exact Decimal arithmetic (no float drift)")
    return result


# ---------------------------------------------------------------------------
# 2. Multi-Year Capital Allocation Waterfall (Where Every Dollar Went)
# ---------------------------------------------------------------------------

def capital_allocation_waterfall(
    records: list[dict],
    *,
    cash_change=None,
    currency="",
    unit="",
    json_out=False,
) -> dict:
    """Aggregate 5-10 years of cash generation and capital deployment."""
    if not records:
        raise ValueError("records list cannot be empty")

    totals = {
        "ocf": _ZERO,
        "capex": _ZERO,
        "maint_capex": _ZERO,
        "growth_capex": _ZERO,
        "acquisitions": _ZERO,
        "buybacks": _ZERO,
        "dividends": _ZERO,
        "sbc": _ZERO,
        "debt_issued": _ZERO,
        "debt_repaid": _ZERO,
        "equity_issued": _ZERO,
        "asset_sales": _ZERO,
        "other_uses": _ZERO,
    }
    has_capex_split = all(
        "maint_capex" in r and "growth_capex" in r for r in records
    )
    years = []
    for row in records:
        years.append(row.get("year"))
        totals["ocf"] = _add(totals["ocf"], exact(row.get("ocf", 0)))
        if "capex" in row and row["capex"] is not None:
            cap = exact(row["capex"])
        elif "maint_capex" in row or "growth_capex" in row:
            cap = _add(exact(row.get("maint_capex", 0)), exact(row.get("growth_capex", 0)))
        else:
            cap = _ZERO
        totals["capex"] = _add(totals["capex"], cap)
        if has_capex_split:
            totals["maint_capex"] = _add(totals["maint_capex"], exact(row["maint_capex"]))
            totals["growth_capex"] = _add(totals["growth_capex"], exact(row["growth_capex"]))
        for k in ("acquisitions", "buybacks", "dividends", "sbc",
                  "debt_issued", "debt_repaid", "equity_issued",
                  "asset_sales", "other_uses"):
            totals[k] = _add(totals[k], exact(row.get(k, 0)))

    n_years = len(records)
    net_debt_change = _sub(totals["debt_issued"], totals["debt_repaid"])
    debt_net_source = max(_ZERO, net_debt_change)
    debt_net_paydown = max(_ZERO, _sub(_ZERO, net_debt_change))

    total_sources = _add(
        _add(_add(totals["ocf"], debt_net_source), totals["equity_issued"]),
        totals["asset_sales"],
    )
    total_uses = _add(
        _add(
            _add(
                _add(_add(totals["capex"], totals["acquisitions"]), totals["buybacks"]),
                totals["dividends"],
            ),
            debt_net_paydown,
        ),
        totals["other_uses"],
    )
    implied_cash_change = _sub(total_sources, total_uses)

    cum_fcf = _sub(totals["ocf"], totals["capex"])
    cum_true_fcf = _sub(cum_fcf, totals["sbc"])
    gross_shareholder_return = _add(totals["buybacks"], totals["dividends"])
    net_buybacks = _sub(totals["buybacks"], totals["sbc"])
    net_shareholder_return = _add(net_buybacks, totals["dividends"])
    reinvestment_total = _add(totals["capex"], totals["acquisitions"])

    # Shares of total uses (or OCF)
    denom = totals["ocf"] if totals["ocf"] > _ZERO else total_sources
    pct_of_ocf = {}
    if denom > _ZERO:
        for k in ("capex", "acquisitions", "buybacks", "dividends", "sbc"):
            pct_of_ocf[k] = _div(totals[k], denom)
        pct_of_ocf["debt_net_paydown"] = _div(debt_net_paydown, denom)
        pct_of_ocf["gross_shareholder_return"] = _div(gross_shareholder_return, denom)
        pct_of_ocf["net_shareholder_return"] = _div(net_shareholder_return, denom)
        pct_of_ocf["reinvestment_total"] = _div(reinvestment_total, denom)
        pct_of_ocf["implied_cash_build"] = _div(implied_cash_change, denom)

    # Regime classification
    warnings_list = []
    if n_years < 5:
        warnings_list.append(
            f"Only {n_years} year(s) supplied; Buffett-grade capital allocation evaluation requires >= 5 years."
        )
    if totals["ocf"] <= _ZERO:
        regime = "CASH BURNER / EXTERNAL-CAPITAL DEPENDENT"
    elif totals["acquisitions"] > totals["capex"] and _div(totals["acquisitions"], totals["ocf"]) > Decimal("0.30"):
        regime = "SERIAL ACQUIRER (M&A-DRIVEN)"
    elif _div(totals["capex"], totals["ocf"]) > Decimal("0.55"):
        regime = "CAPITAL-INTENSIVE REINVESTOR"
    elif _div(net_shareholder_return, totals["ocf"]) > Decimal("0.50"):
        regime = "CASH RETURNER / CANNIBAL"
    elif _div(implied_cash_change, totals["ocf"]) > Decimal("0.35"):
        regime = "CASH HOARDER / BALANCE-SHEET BUILDER"
    else:
        regime = "BALANCED ORGANIC COMPOUNDER"

    if totals["buybacks"] > _ZERO and totals["sbc"] >= totals["buybacks"]:
        warnings_list.append(
            f"Cumulative SBC ({_fmt_amt(totals['sbc'], currency, unit)}) >= Cumulative Buybacks ({_fmt_amt(totals['buybacks'], currency, unit)}): gross buybacks did NOT offset dilution."
        )

    cash_recon_gap = None
    if cash_change is not None:
        cc = exact(cash_change)
        cash_recon_gap = _sub(cc, implied_cash_change)
        if total_sources > _ZERO and _div(cash_recon_gap.copy_abs(), total_sources) > Decimal("0.10"):
            warnings_list.append(
                f"Cash reconciliation gap of {_fmt_amt(cash_recon_gap, currency, unit)} (>10% of sources); check FX effects, investments, or omitted financing items."
            )

    result = {
        "n_years": n_years,
        "years": years,
        "currency": currency,
        "unit": unit,
        "totals": {k: str(v) for k, v in totals.items()},
        "has_capex_split": has_capex_split,
        "cumulative_fcf": str(cum_fcf),
        "cumulative_true_fcf_ex_sbc": str(cum_true_fcf),
        "debt_net_source": str(debt_net_source),
        "debt_net_paydown": str(debt_net_paydown),
        "total_sources": str(total_sources),
        "total_uses": str(total_uses),
        "implied_cash_change": str(implied_cash_change),
        "reported_cash_change": str(exact(cash_change)) if cash_change is not None else None,
        "cash_reconciliation_gap": str(cash_recon_gap) if cash_recon_gap is not None else None,
        "gross_shareholder_return": str(gross_shareholder_return),
        "net_shareholder_return_ex_sbc": str(net_shareholder_return),
        "pct_of_ocf": {k: str(v) for k, v in pct_of_ocf.items()},
        "regime": regime,
        "warnings": warnings_list,
    }

    if json_out:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return result

    period_label = f"{years[0]}-{years[-1]} ({n_years}Y)" if years[0] and years[-1] else f"{n_years}Y"
    print("=" * 68)
    print(f"Capital Allocation Waterfall — {period_label} (Exact Decimal)")
    print("=" * 68)
    print("  [Sources of Cash]")
    print(f"    Operating Cash Flow (OCF):       {_fmt_amt(totals['ocf'], currency, unit)}")
    if debt_net_source > _ZERO:
        print(f"    Net Debt Issued:                 {_fmt_amt(debt_net_source, currency, unit)}")
    if totals["equity_issued"] > _ZERO:
        print(f"    Equity Issued:                   {_fmt_amt(totals['equity_issued'], currency, unit)}")
    if totals["asset_sales"] > _ZERO:
        print(f"    Asset Sales / Divestitures:      {_fmt_amt(totals['asset_sales'], currency, unit)}")
    print(f"    Total Cash Sources:              {_fmt_amt(total_sources, currency, unit)}")
    print()

    def _p(key: str) -> str:
        return f"  ({_fmt_pct(pct_of_ocf[key])} of OCF)" if key in pct_of_ocf else ""

    print("  [Uses of Cash — Where Every Dollar Went]")
    print(f"    Capital Expenditures (CapEx):    {_fmt_amt(totals['capex'], currency, unit)}{_p('capex')}")
    if has_capex_split:
        print(f"      - Maintenance CapEx:           {_fmt_amt(totals['maint_capex'], currency, unit)}")
        print(f"      - Growth CapEx:                {_fmt_amt(totals['growth_capex'], currency, unit)}")
    print(f"    Acquisitions (Net M&A):          {_fmt_amt(totals['acquisitions'], currency, unit)}{_p('acquisitions')}")
    print(f"    Share Repurchases (Gross):       {_fmt_amt(totals['buybacks'], currency, unit)}{_p('buybacks')}")
    print(f"    Cash Dividends:                  {_fmt_amt(totals['dividends'], currency, unit)}{_p('dividends')}")
    if debt_net_paydown > _ZERO:
        print(f"    Net Debt Paydown:                {_fmt_amt(debt_net_paydown, currency, unit)}{_p('debt_net_paydown')}")
    if totals["other_uses"] != _ZERO:
        print(f"    Other Uses:                      {_fmt_amt(totals['other_uses'], currency, unit)}")
    print(f"    Implied Cash/Investment Build:   {_fmt_amt(implied_cash_change, currency, unit)}{_p('implied_cash_build')}")
    print()

    print("  [Economic Reality Check (Net of SBC)]")
    print(f"    Cumulative Reported FCF:         {_fmt_amt(cum_fcf, currency, unit)}")
    print(f"    Cumulative SBC:                  {_fmt_amt(totals['sbc'], currency, unit)}{_p('sbc')}")
    print(f"    Cumulative True FCF (ex-SBC):    {_fmt_amt(cum_true_fcf, currency, unit)}")
    print(f"    Gross Shareholder Return:        {_fmt_amt(gross_shareholder_return, currency, unit)}{_p('gross_shareholder_return')}")
    print(f"    Net Shareholder Return (ex-SBC): {_fmt_amt(net_shareholder_return, currency, unit)}{_p('net_shareholder_return')}")
    if cash_recon_gap is not None:
        print(f"    Reported ΔCash vs Implied Gap:   {_fmt_amt(cash_recon_gap, currency, unit)}")
    print()
    print(f"  Allocation Regime: {regime}")
    for w in warnings_list:
        print(f"  ⚠️  {w}")
    print("\n  ✅ Calculated with exact Decimal arithmetic (no float drift)")
    return result


# ---------------------------------------------------------------------------
# 3. Buffett's $1 Test & Incremental ROIC (ROIIC)
# ---------------------------------------------------------------------------

def dollar_test_and_roiic(
    years: int,
    start_mcap,
    end_mcap,
    cum_net_income,
    cum_dividends,
    *,
    start_earnings=None,
    end_earnings=None,
    cum_buybacks=0,
    cum_sbc=0,
    start_price=None,
    end_price=None,
    cum_retained_eps=None,
    start_invested_capital=None,
    end_invested_capital=None,
    start_nopat=None,
    end_nopat=None,
    cum_nopat=None,
    hurdle=0.10,
    currency="",
    unit="",
    json_out=False,
) -> dict:
    """Compute Buffett's 1984 $1 Test (with multiple decomposition) and Incremental ROIC."""
    if years <= 0:
        raise ValueError("years must be positive")

    sm = exact(start_mcap)
    em = exact(end_mcap)
    cni = exact(cum_net_income)
    cdiv = exact(cum_dividends)
    cbb = exact(cum_buybacks)
    csbc = exact(cum_sbc)
    hurdle_d = exact(hurdle)

    if sm <= _ZERO or em <= _ZERO:
        raise ValueError("start_mcap and end_mcap must be positive")

    delta_mcap = _sub(em, sm)
    classic_retained = _sub(cni, cdiv)
    net_buybacks = _sub(cbb, csbc)
    # Capital retained INSIDE the operating business after both dividends and net buybacks
    operating_retained = _sub(classic_retained, max(_ZERO, net_buybacks))

    # 1. Classic Buffett $1 Test (aggregate market value / retained earnings ex-dividends)
    classic_dollar_ratio = (
        _div(delta_mcap, classic_retained) if classic_retained > _ZERO else None
    )
    # 2. Operating-retained $1 Test (for companies returning cash via buybacks)
    operating_dollar_ratio = (
        _div(delta_mcap, operating_retained) if operating_retained > _ZERO else None
    )
    # 3. Per-share $1 Test (immune to share-count shrinkage from buybacks)
    per_share_dollar_ratio = None
    fundamental_per_share_dollar_ratio = None
    if start_price is not None and end_price is not None and cum_retained_eps is not None:
        sp = exact(start_price)
        ep = exact(end_price)
        cre = exact(cum_retained_eps)
        if cre > _ZERO:
            per_share_dollar_ratio = _div(_sub(ep, sp), cre)

    # 4. Multiple-Expansion vs. Earning-Power Decomposition (prevents P/E bubble illusion!)
    start_pe = None
    end_pe = None
    mcap_cagr = _cagr(sm, em, years)
    earnings_cagr = None
    multiple_cagr = None
    fundamental_delta_mcap = None
    multiple_delta_mcap = None
    fundamental_dollar_ratio = None
    multiple_share_of_gain = None

    if start_earnings is not None and end_earnings is not None:
        se = exact(start_earnings)
        ee = exact(end_earnings)
        if se > _ZERO and ee > _ZERO:
            start_pe = _div(sm, se)
            end_pe = _div(em, ee)
            earnings_cagr = _cagr(se, ee, years)
            multiple_cagr = _cagr(start_pe, end_pe, years)
            # Value at constant starting PE = end_earnings * start_pe
            mcap_constant_pe = _mul(ee, start_pe)
            fundamental_delta_mcap = _sub(mcap_constant_pe, sm)
            multiple_delta_mcap = _sub(em, mcap_constant_pe)
            if classic_retained > _ZERO:
                fundamental_dollar_ratio = _div(fundamental_delta_mcap, classic_retained)
            if delta_mcap != _ZERO:
                multiple_share_of_gain = _div(multiple_delta_mcap, delta_mcap)
            if per_share_dollar_ratio is not None:
                # Deflate ending price back to constant starting PE: captures buyback accretion
                # while stripping out P/E expansion/compression.
                sp = exact(start_price)
                ep = exact(end_price)
                cre = exact(cum_retained_eps)
                ep_const_pe = _mul(ep, _div(start_pe, end_pe))
                fundamental_per_share_dollar_ratio = _div(_sub(ep_const_pe, sp), cre)

    # 5. Incremental ROIC (ROIIC) & Intrinsic Compounding Rate
    delta_ic = None
    delta_nopat = None
    roiic = None
    start_roic = None
    end_roic = None
    reinvestment_rate = None
    intrinsic_compounding = None
    roiic_status = "NOT COMPUTED (missing invested capital / NOPAT)"

    if (
        start_invested_capital is not None
        and end_invested_capital is not None
        and start_nopat is not None
        and end_nopat is not None
    ):
        sic = exact(start_invested_capital)
        eic = exact(end_invested_capital)
        sn = exact(start_nopat)
        en = exact(end_nopat)
        delta_ic = _sub(eic, sic)
        delta_nopat = _sub(en, sn)
        if sic > _ZERO:
            start_roic = _div(sn, sic)
        if eic > _ZERO:
            end_roic = _div(en, eic)

        if delta_ic <= _ZERO:
            if delta_nopat > _ZERO:
                roiic_status = "INFINITE / CAPITAL-FREE GROWTH (ΔInvested Capital <= 0 while NOPAT grew)"
            else:
                roiic_status = "SHRINKING CAPITAL BASE (ΔInvested Capital <= 0 and ΔNOPAT <= 0)"
        else:
            roiic = _div(delta_nopat, delta_ic)
            # Reinvestment rate = ΔIC / Cumulative NOPAT (exact when cum_nopat supplied,
            # else midpoint trapezoid approximation across the period).
            nopat_denom = (
                exact(cum_nopat)
                if cum_nopat is not None
                else _mul(_div(_add(sn, en), Decimal("2")), exact(years))
            )
            if nopat_denom > _ZERO:
                reinvestment_rate = _div(delta_ic, nopat_denom)
                intrinsic_compounding = _mul(reinvestment_rate, roiic)
            if roiic >= Decimal("0.20"):
                roiic_status = "EXCEPTIONAL (ROIIC >= 20%)"
            elif roiic >= hurdle_d:
                roiic_status = f"VALUE-CREATING (ROIIC >= hurdle {_fmt_pct(hurdle_d)})"
            elif roiic > _ZERO:
                roiic_status = f"VALUE-DILUTIVE (0% < ROIIC < hurdle {_fmt_pct(hurdle_d)})"
            else:
                roiic_status = "VALUE-DESTRUCTIVE (NEGATIVE ROIIC)"

    warnings_list = []
    if years < 5:
        warnings_list.append(
            f"Evaluation window is {years} year(s) (< 5Y); Buffett's $1 Test requires at least a 5-year rolling window."
        )
    if (
        multiple_share_of_gain is not None
        and delta_mcap > _ZERO
        and multiple_share_of_gain > Decimal("0.50")
    ):
        warnings_list.append(
            f"Multiple expansion drove {_fmt_pct(multiple_share_of_gain)} (>50%) of market-cap gain! Classic $1 Test is flattered by P/E re-rating, not capital allocation."
        )
    if (
        classic_dollar_ratio is not None
        and fundamental_dollar_ratio is not None
        and classic_dollar_ratio < _ONE
        and fundamental_dollar_ratio >= _ONE
    ):
        warnings_list.append(
            f"Classic market-value $1 Test ({classic_dollar_ratio:.2f}) was depressed by P/E compression ({_fmt_mult(start_pe)} -> {_fmt_mult(end_pe)}); multiple-neutral earning-power $1 Test passed ({fundamental_dollar_ratio:.2f})."
        )
    if (
        classic_dollar_ratio is not None
        and cbb > _ZERO
        and per_share_dollar_ratio is None
    ):
        warnings_list.append(
            "Company executed material buybacks; supply --start-price, --end-price, and --cum-retained-eps for the per-share $1 Test to avoid aggregate distortion."
        )

    # Overall $1 Test verdict (anchored to buyback-clean AND multiple-neutral ratio when available)
    if fundamental_per_share_dollar_ratio is not None:
        anchor_ratio = fundamental_per_share_dollar_ratio
        anchor_label = "Multiple-Neutral Per-Share $1 Test"
    elif fundamental_dollar_ratio is not None:
        anchor_ratio = fundamental_dollar_ratio
        anchor_label = "Multiple-Neutral Aggregate $1 Test"
    elif per_share_dollar_ratio is not None:
        anchor_ratio = per_share_dollar_ratio
        anchor_label = "Per-Share $1 Test"
    else:
        anchor_ratio = classic_dollar_ratio
        anchor_label = "Classic Market-Value $1 Test"
    if anchor_ratio is None:
        dollar_verdict = "NOT APPLICABLE (no positive retained earnings)"
    elif anchor_ratio >= Decimal("1.50"):
        dollar_verdict = f"STRONG PASS ({anchor_ratio:.2f} >= 1.50 via {anchor_label})"
    elif anchor_ratio >= _ONE:
        dollar_verdict = f"PASS ({anchor_ratio:.2f} >= 1.00 via {anchor_label})"
    else:
        dollar_verdict = f"FAIL ({anchor_ratio:.2f} < 1.00 via {anchor_label} — management should distribute cash)"

    result = {
        "years": years,
        "currency": currency,
        "unit": unit,
        "delta_mcap": str(delta_mcap),
        "classic_retained_earnings": str(classic_retained),
        "operating_retained_earnings": str(operating_retained),
        "classic_dollar_test": str(classic_dollar_ratio) if classic_dollar_ratio is not None else None,
        "operating_dollar_test": str(operating_dollar_ratio) if operating_dollar_ratio is not None else None,
        "per_share_dollar_test": str(per_share_dollar_ratio) if per_share_dollar_ratio is not None else None,
        "fundamental_per_share_dollar_test": (
            str(fundamental_per_share_dollar_ratio)
            if fundamental_per_share_dollar_ratio is not None
            else None
        ),
        "start_pe": str(start_pe) if start_pe is not None else None,
        "end_pe": str(end_pe) if end_pe is not None else None,
        "mcap_cagr": str(mcap_cagr) if mcap_cagr is not None else None,
        "earnings_cagr": str(earnings_cagr) if earnings_cagr is not None else None,
        "multiple_cagr": str(multiple_cagr) if multiple_cagr is not None else None,
        "fundamental_delta_mcap": str(fundamental_delta_mcap) if fundamental_delta_mcap is not None else None,
        "multiple_delta_mcap": str(multiple_delta_mcap) if multiple_delta_mcap is not None else None,
        "fundamental_dollar_test": str(fundamental_dollar_ratio) if fundamental_dollar_ratio is not None else None,
        "multiple_share_of_gain": str(multiple_share_of_gain) if multiple_share_of_gain is not None else None,
        "start_roic": str(start_roic) if start_roic is not None else None,
        "end_roic": str(end_roic) if end_roic is not None else None,
        "delta_invested_capital": str(delta_ic) if delta_ic is not None else None,
        "delta_nopat": str(delta_nopat) if delta_nopat is not None else None,
        "roiic": str(roiic) if roiic is not None else None,
        "implied_reinvestment_rate": str(reinvestment_rate) if reinvestment_rate is not None else None,
        "implied_intrinsic_compounding": str(intrinsic_compounding) if intrinsic_compounding is not None else None,
        "roiic_status": roiic_status,
        "dollar_test_verdict": dollar_verdict,
        "warnings": warnings_list,
    }

    if json_out:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return result

    print("=" * 68)
    print(f"Buffett $1 Test & Incremental ROIC (ROIIC) — {years}Y Window")
    print("=" * 68)
    print("  [1. Buffett's 1984 $1 Test]")
    print(f"    Δ Market Cap:                        {_fmt_amt(delta_mcap, currency, unit)}")
    print(f"    Retained Earnings (NI - Divs):       {_fmt_amt(classic_retained, currency, unit)}")
    if cbb > _ZERO:
        print(f"    Operating Retained (ex Net Buyback): {_fmt_amt(operating_retained, currency, unit)}")
    if classic_dollar_ratio is not None:
        print(f"    Classic Market-Value $1 Test:        {classic_dollar_ratio:.2f} per 1.00 retained")
    if operating_dollar_ratio is not None and cbb > _ZERO:
        print(f"    Operating-Retained $1 Test:          {operating_dollar_ratio:.2f} per 1.00 retained")
    if per_share_dollar_ratio is not None:
        print(f"    Per-Share $1 Test (buyback-clean):   {per_share_dollar_ratio:.2f} per 1.00 retained EPS")
    print()

    if fundamental_delta_mcap is not None:
        print("  [2. Multiple-Expansion vs. Earning-Power Decomposition]")
        print(f"    Start PE -> End PE:                  {_fmt_mult(start_pe)} -> {_fmt_mult(end_pe)}")
        print(f"    Market Cap CAGR:                     {_fmt_pct(mcap_cagr, signed=True)}")
        print(f"    Earnings CAGR:                       {_fmt_pct(earnings_cagr, signed=True)}")
        print(f"    Multiple Shift CAGR:                 {_fmt_pct(multiple_cagr, signed=True)}")
        print(f"    Value Gain from Earnings (const PE): {_fmt_amt(fundamental_delta_mcap, currency, unit)}")
        print(f"    Value Gain from Multiple Shift:      {_fmt_amt(multiple_delta_mcap, currency, unit)}")
        if fundamental_dollar_ratio is not None:
            print(f"    Multiple-Neutral Aggregate $1 Test:  {fundamental_dollar_ratio:.2f} per 1.00 retained")
        if fundamental_per_share_dollar_ratio is not None:
            print(f"    Multiple-Neutral Per-Share $1 Test:  {fundamental_per_share_dollar_ratio:.2f} per 1.00 retained EPS")
        print()

    print("  [3. Incremental ROIC (ROIIC)]")
    if delta_ic is not None:
        if start_roic is not None and end_roic is not None:
            print(f"    Stock ROIC (Start -> End):           {_fmt_pct(start_roic)} -> {_fmt_pct(end_roic)}")
        print(f"    Δ Invested Capital:                  {_fmt_amt(delta_ic, currency, unit)}")
        print(f"    Δ NOPAT:                             {_fmt_amt(delta_nopat, currency, unit)}")
        if roiic is not None:
            print(f"    Incremental ROIC (ROIIC):            {_fmt_pct(roiic)}")
            if reinvestment_rate is not None:
                print(f"    Implied Reinvestment Rate:           {_fmt_pct(reinvestment_rate)}")
                print(f"    Implied Intrinsic Compounding:       {_fmt_pct(intrinsic_compounding)}")
    print(f"    ROIIC Assessment:                    {roiic_status}")
    print()
    print(f"  $1 Test Verdict: {dollar_verdict}")
    for w in warnings_list:
        print(f"  ⚠️  {w}")
    print("\n  ✅ Calculated with exact Decimal arithmetic (no float drift)")
    return result


# ---------------------------------------------------------------------------
# 4. Buyback Quality & Anti-Dilution Audit (Netting SBC + Timing Discipline)
# ---------------------------------------------------------------------------

def buyback_quality_audit(
    records: list[dict],
    *,
    current_price=None,
    intrinsic_value=None,
    market_cap=None,
    currency="",
    unit="",
    json_out=False,
) -> dict:
    """Audit share repurchases for true share reduction, SBC mop-up, and timing discipline."""
    if not records:
        raise ValueError("records list cannot be empty")

    cum_buybacks = _ZERO
    cum_sbc = _ZERO
    total_shares_bought = _ZERO
    spend_for_price = _ZERO
    pe_weighted_num = _ZERO
    pe_weighted_den = _ZERO
    pe_simple_vals: list[Decimal] = []

    for row in records:
        bb = exact(row.get("buybacks", 0))
        sbc = exact(row.get("sbc", 0))
        if bb < _ZERO or sbc < _ZERO:
            raise ValueError("buybacks and sbc must be non-negative")
        cum_buybacks = _add(cum_buybacks, bb)
        cum_sbc = _add(cum_sbc, sbc)

        if row.get("shares_repurchased") is not None:
            sh_b = exact(row["shares_repurchased"])
            if sh_b > _ZERO and bb > _ZERO:
                total_shares_bought = _add(total_shares_bought, sh_b)
                spend_for_price = _add(spend_for_price, bb)
        elif row.get("avg_price") is not None and bb > _ZERO:
            ap = exact(row["avg_price"])
            if ap > _ZERO:
                total_shares_bought = _add(total_shares_bought, _div(bb, ap))
                spend_for_price = _add(spend_for_price, bb)

        if row.get("avg_pe") is not None:
            pe_v = exact(row["avg_pe"])
            if pe_v > _ZERO:
                pe_simple_vals.append(pe_v)
                if bb > _ZERO:
                    pe_weighted_num = _add(pe_weighted_num, _mul(bb, pe_v))
                    pe_weighted_den = _add(pe_weighted_den, bb)

    n_years = len(records)
    shares_start = exact(records[0]["shares_start"]) if records[0].get("shares_start") is not None else None
    shares_end = exact(records[-1]["shares_end"]) if records[-1].get("shares_end") is not None else None

    total_share_change_pct = None
    annual_share_cagr = None
    if shares_start is not None and shares_end is not None and shares_start > _ZERO and shares_end > _ZERO:
        total_share_change_pct = _div(_sub(shares_end, shares_start), shares_start)
        annual_share_cagr = _cagr(shares_start, shares_end, n_years)

    sbc_absorption = _div(cum_sbc, cum_buybacks) if cum_buybacks > _ZERO else None
    net_buybacks = _sub(cum_buybacks, cum_sbc)

    gross_bb_yield_ann = None
    net_bb_yield_ann = None
    if market_cap is not None:
        mcap = exact(market_cap)
        if mcap > _ZERO:
            gross_bb_yield_ann = _div(_div(cum_buybacks, exact(n_years)), mcap)
            net_bb_yield_ann = _div(_div(net_buybacks, exact(n_years)), mcap)

    weighted_avg_price = (
        _div(spend_for_price, total_shares_bought) if total_shares_bought > _ZERO else None
    )

    buyback_roi_vs_current = None
    value_created_vs_current = None
    if weighted_avg_price is not None and current_price is not None:
        cp = exact(current_price)
        buyback_roi_vs_current = _div(_sub(cp, weighted_avg_price), weighted_avg_price)
        value_created_vs_current = _mul(total_shares_bought, _sub(cp, weighted_avg_price))

    buyback_roi_vs_iv = None
    if weighted_avg_price is not None and intrinsic_value is not None:
        iv = exact(intrinsic_value)
        buyback_roi_vs_iv = _div(_sub(iv, weighted_avg_price), weighted_avg_price)

    simple_avg_pe = None
    spend_weighted_pe = None
    timing_verdict = "NOT MEASURED (supply yearly avg_pe to audit timing discipline)"
    if pe_simple_vals and pe_weighted_den > _ZERO:
        simple_avg_pe = _div(sum(pe_simple_vals, _ZERO), exact(len(pe_simple_vals)))
        spend_weighted_pe = _div(pe_weighted_num, pe_weighted_den)
        pe_diff_pct = _div(_sub(spend_weighted_pe, simple_avg_pe), simple_avg_pe)
        if pe_diff_pct <= Decimal("-0.05"):
            timing_verdict = "COUNTER-CYCLICAL / BUFFETT-GRADE (bought heavier at lower multiples)"
        elif pe_diff_pct >= Decimal("0.05"):
            timing_verdict = "PRO-CYCLICAL / VALUE-DESTRUCTIVE TIMING (bought heavier at peak multiples)"
        else:
            timing_verdict = "MECHANICAL / PRICE-AGNOSTIC (flat cadence regardless of valuation)"

    # Overall classification
    warnings_list = []
    if cum_buybacks == _ZERO:
        verdict = "NO BUYBACKS" if (total_share_change_pct is None or total_share_change_pct <= Decimal("0.02")) else "NET DILUTER (NO BUYBACKS)"
    elif total_share_change_pct is not None and total_share_change_pct > Decimal("0.02"):
        verdict = "NET DILUTER — BUYBACKS FAILED TO OFFSET DILUTION"
        warnings_list.append(
            f"Diluted share count GREW {_fmt_pct(total_share_change_pct, signed=True)} despite spending {_fmt_amt(cum_buybacks, currency, unit)} on buybacks."
        )
    elif sbc_absorption is not None and sbc_absorption >= Decimal("0.70"):
        verdict = "SBC MOP-UP (MOSTLY OFFSET DILUTION, MINIMAL TRUE SHRINK)"
        warnings_list.append(
            f"SBC absorbed {_fmt_pct(sbc_absorption)} of gross buyback spend."
        )
    elif (
        annual_share_cagr is not None
        and annual_share_cagr <= Decimal("-0.02")
        and "PRO-CYCLICAL" not in timing_verdict
    ):
        verdict = "VALUE-CREATING CANNIBAL (REAL SHARE REDUCTION + DISCIPLINED TIMING)"
    elif "PRO-CYCLICAL" in timing_verdict:
        verdict = "MIXED / PRO-CYCLICAL BUYBACKS (CHECK PRICE PAID VS INTRINSIC VALUE)"
        warnings_list.append("Management concentrated buybacks at above-average P/E multiples.")
    else:
        verdict = "MODERATE SHARE REDUCER"

    if buyback_roi_vs_current is not None and buyback_roi_vs_current < _ZERO:
        warnings_list.append(
            f"Weighted average buyback price ({weighted_avg_price:.2f}) is ABOVE current price ({exact(current_price):.2f}); cumulative buybacks are underwater ({_fmt_pct(buyback_roi_vs_current, signed=True)})."
        )

    result = {
        "n_years": n_years,
        "currency": currency,
        "unit": unit,
        "cumulative_buybacks": str(cum_buybacks),
        "cumulative_sbc": str(cum_sbc),
        "net_buybacks_ex_sbc": str(net_buybacks),
        "sbc_absorption_ratio": str(sbc_absorption) if sbc_absorption is not None else None,
        "shares_start": str(shares_start) if shares_start is not None else None,
        "shares_end": str(shares_end) if shares_end is not None else None,
        "total_share_change_pct": str(total_share_change_pct) if total_share_change_pct is not None else None,
        "annual_share_cagr": str(annual_share_cagr) if annual_share_cagr is not None else None,
        "avg_annual_gross_buyback_yield": str(gross_bb_yield_ann) if gross_bb_yield_ann is not None else None,
        "avg_annual_net_buyback_yield": str(net_bb_yield_ann) if net_bb_yield_ann is not None else None,
        "weighted_avg_buyback_price": str(weighted_avg_price) if weighted_avg_price is not None else None,
        "buyback_roi_vs_current": str(buyback_roi_vs_current) if buyback_roi_vs_current is not None else None,
        "value_created_vs_current": str(value_created_vs_current) if value_created_vs_current is not None else None,
        "buyback_roi_vs_intrinsic": str(buyback_roi_vs_iv) if buyback_roi_vs_iv is not None else None,
        "simple_avg_pe": str(simple_avg_pe) if simple_avg_pe is not None else None,
        "spend_weighted_pe": str(spend_weighted_pe) if spend_weighted_pe is not None else None,
        "timing_verdict": timing_verdict,
        "verdict": verdict,
        "warnings": warnings_list,
    }

    if json_out:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return result

    print("=" * 68)
    print(f"Buyback Quality & Anti-Dilution Audit — {n_years}Y (Exact Decimal)")
    print("=" * 68)
    print(f"  Cumulative Gross Buybacks:       {_fmt_amt(cum_buybacks, currency, unit)}")
    print(f"  Cumulative SBC:                  {_fmt_amt(cum_sbc, currency, unit)}")
    print(f"  Net Buybacks (ex-SBC):           {_fmt_amt(net_buybacks, currency, unit)}")
    if sbc_absorption is not None:
        print(f"  SBC Absorption Ratio (SBC/BB):   {_fmt_pct(sbc_absorption)}")
    if total_share_change_pct is not None:
        print(f"  Diluted Shares (Start -> End):   {shares_start} -> {shares_end}")
        print(f"  Total Share Count Change:        {_fmt_pct(total_share_change_pct, signed=True)} (Annual CAGR: {_fmt_pct(annual_share_cagr, signed=True)})")
    if gross_bb_yield_ann is not None:
        print(f"  Avg Annual Buyback Yield (Gross / Net): {_fmt_pct(gross_bb_yield_ann)} / {_fmt_pct(net_bb_yield_ann)}")
    if weighted_avg_price is not None:
        print(f"  Spend-Weighted Avg Buyback Price: {currency} {weighted_avg_price:,.2f}")
    if buyback_roi_vs_current is not None:
        print(f"  Buyback Return vs Current Price: {_fmt_pct(buyback_roi_vs_current, signed=True)} (Implied Gain/Loss: {_fmt_amt(value_created_vs_current, currency, unit)})")
    if buyback_roi_vs_iv is not None:
        print(f"  Buyback Discount/Premium vs IV:  {_fmt_pct(buyback_roi_vs_iv, signed=True)}")
    if simple_avg_pe is not None and spend_weighted_pe is not None:
        print(f"  Timing Audit (Spend-Wtd PE vs Simple Avg PE): {_fmt_mult(spend_weighted_pe)} vs {_fmt_mult(simple_avg_pe)}")
    print(f"  Timing Discipline:               {timing_verdict}")
    print()
    print(f"  Verdict: {verdict}")
    for w in warnings_list:
        print(f"  ⚠️  {w}")
    print("\n  ✅ Calculated with exact Decimal arithmetic (no float drift)")
    return result


# ---------------------------------------------------------------------------
# 5. Pre-Release Discipline Audit Gate (exit 0 = PASS, exit 1 = REJECT)
# ---------------------------------------------------------------------------

_VALID_SBC_MODES = {"ni-already-deducted", "ocf-deducted", "both-reconciled"}
_BAD_SBC_MODES = {"ocf-ignored", "ni-double-subtracted", "unknown"}


def audit_capital_allocation(
    *,
    years: int,
    currency: str,
    maint_capex,
    total_capex,
    da,
    sbc_mode: str,
    cash_split_verified: bool = False,
    short_window_justified: bool = False,
    low_maint_justified: bool = False,
    financial_archetype: bool = False,
    json_out=False,
) -> tuple[bool, dict]:
    """Run hard pre-release checks CA1-CA5 before publishing a Capital Allocation report."""
    failures: list[str] = []
    warnings_list: list[str] = []

    m_capex = exact(maint_capex)
    t_capex = exact(total_capex)
    da_d = exact(da)

    # CA1: Multi-year evaluation horizon (>= 5 years unless justified for young IPO)
    if years < 5:
        if short_window_justified:
            warnings_list.append(
                f"CA1 [WARN]: Window is {years}Y (<5Y), allowed only because short listing history is explicitly disclosed."
            )
        else:
            failures.append(
                f"CA1 [FAIL]: Evaluation window is {years}Y (<5Y). Use >=5Y history or pass --short-window-justified for newly listed companies."
            )

    # CA2: SBC accounting integrity (neither omitted from OCF nor double-counted in NI)
    mode_norm = sbc_mode.strip().lower()
    if mode_norm in _BAD_SBC_MODES or mode_norm not in _VALID_SBC_MODES:
        failures.append(
            f"CA2 [FAIL]: Invalid/unsafe SBC treatment '{sbc_mode}'. Must be one of {sorted(_VALID_SBC_MODES)}."
        )

    # CA3: Maintenance CapEx bounds (skipped only for pure financial/insurance archetype)
    if not financial_archetype:
        if m_capex < _ZERO or t_capex < _ZERO:
            failures.append("CA3 [FAIL]: CapEx inputs must be non-negative magnitudes.")
        elif m_capex > t_capex:
            failures.append(
                f"CA3 [FAIL]: Maintenance CapEx ({m_capex}) exceeds Total CapEx ({t_capex})."
            )
        elif da_d > _ZERO and m_capex < _mul(Decimal("0.5"), da_d):
            if low_maint_justified:
                warnings_list.append(
                    f"CA3 [WARN]: Maintenance CapEx ({m_capex}) < 50% of D&A ({da_d}); justification must appear in report."
                )
            else:
                failures.append(
                    f"CA3 [FAIL]: Maintenance CapEx ({m_capex}) < 50% of D&A ({da_d}) without --low-maint-justified; risk of inflating Owner Earnings."
                )

    # CA4: Restricted / operating cash vs excess cash guard (aligned with evals R-D03)
    if not cash_split_verified:
        failures.append(
            "CA4 [FAIL]: Excess cash vs restricted/operating cash split not verified (--cash-split-verified required)."
        )

    # CA5: Explicit single reporting currency
    if not currency or not currency.strip():
        failures.append("CA5 [FAIL]: Reporting currency must be explicitly specified (e.g., USD, HKD, CNY, TWD).")

    passed = len(failures) == 0
    payload = {
        "verdict": "PASS" if passed else "REJECT",
        "years": years,
        "currency": currency,
        "sbc_mode": mode_norm,
        "failures": failures,
        "warnings": warnings_list,
    }

    if json_out:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return passed, payload

    print("=" * 68)
    print("Capital Allocation Pre-Release Audit (CA1 - CA5)")
    print("=" * 68)
    print(f"  Window: {years}Y | Currency: {currency or 'MISSING'} | SBC Mode: {mode_norm}")
    print()
    if failures:
        for f in failures:
            print(f"  ❌ {f}")
    if warnings_list:
        for w in warnings_list:
            print(f"  ⚠️  {w}")
    if passed:
        print("  ✅ 【准出 / PASS】All capital-allocation discipline checks passed.")
    else:
        print("  ❌ 【打回 / REJECT】Resolve all failed checks before publishing report.")
    return passed, payload


# ---------------------------------------------------------------------------
# CLI Entry Point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Capital Allocation & Owner Earnings Toolkit — Exact Decimal Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command")

    # owner-earnings
    oe = sub.add_parser("owner-earnings", help="Buffett 1986 Owner Earnings & Napkin-Math Test")
    oe.add_argument("--net-income", required=True, help="GAAP Net Income (already net of SBC)")
    oe.add_argument("--da", required=True, help="Depreciation & Amortization")
    oe.add_argument("--other-non-cash", default="0", help="Other non-cash charges (EXCLUDING SBC)")
    oe.add_argument("--maint-capex", required=True, help="Estimated Maintenance CapEx (positive magnitude)")
    oe.add_argument("--total-capex", default=None, help="Total CapEx (defaults to maint-capex)")
    oe.add_argument("--working-cap-drain", default="0", help="Structural annual working capital cash drain")
    oe.add_argument("--ocf", default=None, help="GAAP Operating Cash Flow (enables Method B reconciliation)")
    oe.add_argument("--sbc", default="0", help="Stock-Based Compensation (deducted from OCF in Method B)")
    oe.add_argument("--market-cap", required=True, help="Current Market Cap (same unit as cash flows)")
    oe.add_argument("--net-debt", default="0", help="Total Debt minus Excess Cash (negative = net excess cash)")
    oe.add_argument("--rf", default="0.045", help="10Y Risk-Free Rate in same currency (decimal, e.g. 0.045)")
    oe.add_argument("--hurdle", default="0.10", help="Target annual hurdle rate (decimal, e.g. 0.10)")
    oe.add_argument("--est-growth", default=None, help="Conservative reinvestment growth estimate (decimal)")
    oe.add_argument("--currency", default="")
    oe.add_argument("--unit", default="")
    oe.add_argument("--json", action="store_true", dest="json_out")

    # waterfall
    wf = sub.add_parser("waterfall", help="5-10Y Capital Allocation Waterfall")
    wf.add_argument("--data", required=True, help="JSON list of yearly dicts or @path/to/file.json")
    wf.add_argument("--cash-change", default=None, help="Observed net change in cash & investments over period")
    wf.add_argument("--currency", default="")
    wf.add_argument("--unit", default="")
    wf.add_argument("--json", action="store_true", dest="json_out")

    # dollar-test
    dt = sub.add_parser("dollar-test", help="Buffett 1984 $1 Test & Incremental ROIC (ROIIC)")
    dt.add_argument("--years", type=int, required=True, help="Evaluation horizon in years (target 5-10)")
    dt.add_argument("--start-mcap", required=True)
    dt.add_argument("--end-mcap", required=True)
    dt.add_argument("--cum-net-income", required=True, help="Cumulative GAAP Net Income over period")
    dt.add_argument("--cum-dividends", default="0", help="Cumulative cash dividends paid over period")
    dt.add_argument("--cum-buybacks", default="0", help="Cumulative gross buybacks over period")
    dt.add_argument("--cum-sbc", default="0", help="Cumulative SBC over period")
    dt.add_argument("--start-earnings", default=None, help="Starting normalized earnings (for PE decomposition)")
    dt.add_argument("--end-earnings", default=None, help="Ending normalized earnings (for PE decomposition)")
    dt.add_argument("--start-price", default=None, help="Split-adjusted starting share price (per-share $1 test)")
    dt.add_argument("--end-price", default=None, help="Current ending share price (per-share $1 test)")
    dt.add_argument("--cum-retained-eps", default=None, help="Cumulative (EPS - DPS) over period")
    dt.add_argument("--start-invested-capital", default=None)
    dt.add_argument("--end-invested-capital", default=None)
    dt.add_argument("--start-nopat", default=None)
    dt.add_argument("--end-nopat", default=None)
    dt.add_argument("--cum-nopat", default=None, help="Exact cumulative NOPAT over period (optional)")
    dt.add_argument("--hurdle", default="0.10")
    dt.add_argument("--currency", default="")
    dt.add_argument("--unit", default="")
    dt.add_argument("--json", action="store_true", dest="json_out")

    # buyback-audit
    bb = sub.add_parser("buyback-audit", help="Buyback Quality, SBC Absorption & Timing Audit")
    bb.add_argument("--data", required=True, help="JSON list of yearly dicts or @path/to/file.json")
    bb.add_argument("--current-price", default=None)
    bb.add_argument("--intrinsic-value", default=None)
    bb.add_argument("--market-cap", default=None, help="Current market cap (same unit as buybacks)")
    bb.add_argument("--currency", default="")
    bb.add_argument("--unit", default="")
    bb.add_argument("--json", action="store_true", dest="json_out")

    # audit
    au = sub.add_parser("audit", help="Pre-release discipline gate (CA1-CA5)")
    au.add_argument("--years", type=int, required=True)
    au.add_argument("--currency", required=True)
    au.add_argument("--maint-capex", default="0")
    au.add_argument("--total-capex", default="0")
    au.add_argument("--da", default="0")
    au.add_argument(
        "--sbc-mode",
        required=True,
        help="One of: ni-already-deducted, ocf-deducted, both-reconciled (bad: ocf-ignored, ni-double-subtracted)",
    )
    au.add_argument("--cash-split-verified", action="store_true")
    au.add_argument("--short-window-justified", action="store_true")
    au.add_argument("--low-maint-justified", action="store_true")
    au.add_argument("--financial-archetype", action="store_true")
    au.add_argument("--json", action="store_true", dest="json_out")

    return parser


def main(argv=None) -> int:
    _force_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "owner-earnings":
            owner_earnings_analysis(
                net_income=args.net_income,
                da=args.da,
                maint_capex=args.maint_capex,
                market_cap=args.market_cap,
                other_non_cash=args.other_non_cash,
                working_cap_drain=args.working_cap_drain,
                ocf=args.ocf,
                sbc=args.sbc,
                total_capex=args.total_capex,
                net_debt=args.net_debt,
                rf=args.rf,
                hurdle=args.hurdle,
                est_growth=args.est_growth,
                currency=args.currency,
                unit=args.unit,
                json_out=args.json_out,
            )
            return 0
        if args.command == "waterfall":
            records = _load_json_arg(args.data)
            capital_allocation_waterfall(
                records,
                cash_change=args.cash_change,
                currency=args.currency,
                unit=args.unit,
                json_out=args.json_out,
            )
            return 0
        if args.command == "dollar-test":
            dollar_test_and_roiic(
                years=args.years,
                start_mcap=args.start_mcap,
                end_mcap=args.end_mcap,
                cum_net_income=args.cum_net_income,
                cum_dividends=args.cum_dividends,
                start_earnings=args.start_earnings,
                end_earnings=args.end_earnings,
                cum_buybacks=args.cum_buybacks,
                cum_sbc=args.cum_sbc,
                start_price=args.start_price,
                end_price=args.end_price,
                cum_retained_eps=args.cum_retained_eps,
                start_invested_capital=args.start_invested_capital,
                end_invested_capital=args.end_invested_capital,
                start_nopat=args.start_nopat,
                end_nopat=args.end_nopat,
                cum_nopat=args.cum_nopat,
                hurdle=args.hurdle,
                currency=args.currency,
                unit=args.unit,
                json_out=args.json_out,
            )
            return 0
        if args.command == "buyback-audit":
            records = _load_json_arg(args.data)
            buyback_quality_audit(
                records,
                current_price=args.current_price,
                intrinsic_value=args.intrinsic_value,
                market_cap=args.market_cap,
                currency=args.currency,
                unit=args.unit,
                json_out=args.json_out,
            )
            return 0
        if args.command == "audit":
            passed, _ = audit_capital_allocation(
                years=args.years,
                currency=args.currency,
                maint_capex=args.maint_capex,
                total_capex=args.total_capex,
                da=args.da,
                sbc_mode=args.sbc_mode,
                cash_split_verified=args.cash_split_verified,
                short_window_justified=args.short_window_justified,
                low_maint_justified=args.low_maint_justified,
                financial_archetype=args.financial_archetype,
                json_out=args.json_out,
            )
            return 0 if passed else 1
    except (ValueError, ZeroDivisionError, json.JSONDecodeError, OSError) as exc:
        print(f"  ❌ Input / calculation error: {exc}", file=sys.stderr)
        return 2

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
