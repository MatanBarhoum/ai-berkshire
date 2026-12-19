#!/usr/bin/env python3
"""Unit tests for tools/capital_allocation.py.

Covers:
  - Exact Decimal arithmetic (no float drift)
  - Owner Earnings Method A (from GAAP NI, no SBC double-counting) vs Method B (from OCF ex-SBC)
  - Napkin-math obviousness classification & warnings
  - Multi-year Capital Allocation Waterfall & cash-conservation / SBC checks
  - Buffett $1 Test: aggregate, operating-retained, per-share, multiple-expansion trap, P/E compression
  - Incremental ROIC (ROIIC): normal, negative ΔIC (capital-free growth), exact cum_nopat
  - Buyback quality audit: SBC absorption, net share reduction, pro-cyclical vs counter-cyclical timing
  - Pre-release audit gate CA1-CA5 & exit codes
  - Windows GBK console survival (matching tests/test_financial_rigor.py)
"""

import io
import json
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from decimal import Decimal

_TOOLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools")
sys.path.insert(0, _TOOLS)

import capital_allocation as CA  # noqa: E402


def _run_cli(args, encoding="utf-8"):
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = encoding
    env.pop("PYTHONUTF8", None)
    return subprocess.run(
        [sys.executable, os.path.join(_TOOLS, "capital_allocation.py")] + args,
        capture_output=True,
        env=env,
    )


class TestOwnerEarnings(unittest.TestCase):

    def test_exact_decimal_no_double_counting_sbc(self):
        # NI=100 (already after SBC=8), DA=12, MaintCapEx=10, TotalCapEx=18, OCF=118
        # Method A = 100 + 12 - 10 = 102
        # Method B = OCF(118) - SBC(8) - MaintCapEx(10) = 100
        # Conservative primary = min(102, 100) = 100
        # Reported FCF = 118 - 18 = 100; True FCF ex-SBC = 118 - 8 - 18 = 92; Growth CapEx = 8
        with redirect_stdout(io.StringIO()):
            res = CA.owner_earnings_analysis(
                net_income="100",
                da="12",
                maint_capex="10",
                total_capex="18",
                ocf="118",
                sbc="8",
                market_cap="1000",
                rf="0.045",
                hurdle="0.10",
                currency="USD",
                unit="B",
            )
        self.assertEqual(Decimal(res["method_a_owner_earnings"]), Decimal("102"))
        self.assertEqual(Decimal(res["method_b_owner_earnings"]), Decimal("100"))
        self.assertEqual(Decimal(res["primary_owner_earnings"]), Decimal("100"))
        self.assertEqual(Decimal(res["reported_fcf"]), Decimal("100"))
        self.assertEqual(Decimal(res["true_fcf_ex_sbc"]), Decimal("92"))
        self.assertEqual(Decimal(res["growth_capex"]), Decimal("8"))
        self.assertEqual(Decimal(res["owner_earnings_yield_mcap"]), Decimal("0.1"))
        self.assertEqual(Decimal(res["required_growth_for_hurdle"]), Decimal("0"))
        self.assertIn("FAT PITCH", res["obviousness_verdict"])

    def test_spreadsheet_required_when_expensive(self):
        # Owner Earnings = 20 on Market Cap 1000 -> 2% yield < rf 4.5% -> Spreadsheet Required
        with redirect_stdout(io.StringIO()):
            res = CA.owner_earnings_analysis(
                net_income="20",
                da="5",
                maint_capex="5",
                market_cap="1000",
                rf="0.045",
                hurdle="0.10",
            )
        self.assertEqual(Decimal(res["owner_earnings_yield_mcap"]), Decimal("0.02"))
        self.assertEqual(Decimal(res["required_growth_for_hurdle"]), Decimal("0.08"))
        self.assertIn("SPREADSHEET REQUIRED", res["obviousness_verdict"])

    def test_warns_when_maint_capex_too_low_vs_da_or_large_reconciliation_gap(self):
        with redirect_stdout(io.StringIO()):
            res = CA.owner_earnings_analysis(
                net_income="100",
                da="20",
                maint_capex="5",
                total_capex="25",
                ocf="180",
                sbc="10",
                market_cap="1500",
            )
        joined = " ".join(res["warnings"])
        self.assertIn("50% of D&A", joined)
        self.assertIn(">15%", joined)

    def test_rejects_total_capex_below_maint_capex(self):
        with self.assertRaises(ValueError):
            CA.owner_earnings_analysis(
                net_income="50", da="10", maint_capex="15", total_capex="10", market_cap="500"
            )


class TestWaterfall(unittest.TestCase):

    def test_five_year_cannibal_and_sbc_netting(self):
        records = [
            {"year": y, "ocf": 100, "maint_capex": 8, "growth_capex": 4,
             "acquisitions": 2, "buybacks": 60, "dividends": 15, "sbc": 10}
            for y in range(2021, 2026)
        ]
        with redirect_stdout(io.StringIO()):
            res = CA.capital_allocation_waterfall(records, cash_change="55", currency="USD", unit="B")
        self.assertEqual(res["n_years"], 5)
        self.assertEqual(Decimal(res["totals"]["ocf"]), Decimal("500"))
        self.assertEqual(Decimal(res["totals"]["capex"]), Decimal("60"))
        self.assertEqual(Decimal(res["cumulative_fcf"]), Decimal("440"))
        self.assertEqual(Decimal(res["cumulative_true_fcf_ex_sbc"]), Decimal("390"))
        self.assertEqual(Decimal(res["gross_shareholder_return"]), Decimal("375"))
        self.assertEqual(Decimal(res["net_shareholder_return_ex_sbc"]), Decimal("325"))
        # Implied cash build = 500 - (60 + 10 + 300 + 75) = 55 -> gap = 0
        self.assertEqual(Decimal(res["implied_cash_change"]), Decimal("55"))
        self.assertEqual(Decimal(res["cash_reconciliation_gap"]), Decimal("0"))
        self.assertEqual(res["regime"], "CASH RETURNER / CANNIBAL")
        self.assertEqual(res["warnings"], [])

    def test_flags_sbc_exceeding_buybacks_and_short_window(self):
        records = [
            {"year": 2024, "ocf": 50, "capex": 10, "buybacks": 12, "sbc": 15, "dividends": 0},
            {"year": 2025, "ocf": 60, "capex": 12, "buybacks": 10, "sbc": 14, "dividends": 0},
        ]
        with redirect_stdout(io.StringIO()):
            res = CA.capital_allocation_waterfall(records)
        joined = " ".join(res["warnings"])
        self.assertIn("require", joined.lower())
        self.assertIn("did NOT offset dilution", joined)


class TestDollarTestAndROIIC(unittest.TestCase):

    def test_detects_multiple_expansion_trap(self):
        # Earnings barely grew (50 -> 55), retained 250, yet Market Cap jumped 500 -> 1100
        # solely because PE doubled (10x -> 20x).
        # Classic $1 test = 600 / 250 = 2.40 (looks great!)
        # Multiple-neutral fundamental gain = (55 * 10) - 500 = 50 -> 50 / 250 = 0.20 (FAIL!)
        with redirect_stdout(io.StringIO()):
            res = CA.dollar_test_and_roiic(
                years=5,
                start_mcap="500",
                end_mcap="1100",
                cum_net_income="250",
                cum_dividends="0",
                start_earnings="50",
                end_earnings="55",
                start_invested_capital="200",
                end_invested_capital="450",
                start_nopat="50",
                end_nopat="55",
                cum_nopat="260",
            )
        self.assertEqual(Decimal(res["classic_dollar_test"]), Decimal("2.4"))
        self.assertEqual(Decimal(res["fundamental_dollar_test"]), Decimal("0.2"))
        self.assertIn("FAIL", res["dollar_test_verdict"])
        self.assertEqual(Decimal(res["roiic"]), Decimal("0.02"))
        self.assertIn("VALUE-DILUTIVE", res["roiic_status"])
        self.assertTrue(any("Multiple expansion" in w for w in res["warnings"]))

    def test_recognizes_pe_compression_on_strong_allocator(self):
        # Earnings doubled (50 -> 100), retained 250, PE compressed 30x -> 16x
        # Start mcap 1500 -> End mcap 1600 (classic $1 test = 100/250 = 0.40)
        # Constant-PE value = 100 * 30 = 3000 -> fundamental gain = 1500 -> 1500/250 = 6.00!
        with redirect_stdout(io.StringIO()):
            res = CA.dollar_test_and_roiic(
                years=5,
                start_mcap="1500",
                end_mcap="1600",
                cum_net_income="300",
                cum_dividends="50",
                start_earnings="50",
                end_earnings="100",
            )
        self.assertEqual(Decimal(res["classic_dollar_test"]), Decimal("0.4"))
        self.assertEqual(Decimal(res["fundamental_dollar_test"]), Decimal("6"))
        self.assertIn("STRONG PASS", res["dollar_test_verdict"])
        self.assertTrue(any("P/E compression" in w for w in res["warnings"]))

    def test_capital_free_growth_negative_delta_ic(self):
        with redirect_stdout(io.StringIO()):
            res = CA.dollar_test_and_roiic(
                years=5,
                start_mcap="1000",
                end_mcap="2000",
                cum_net_income="400",
                cum_dividends="100",
                start_invested_capital="100",
                end_invested_capital="80",
                start_nopat="60",
                end_nopat="110",
            )
        self.assertIsNone(res["roiic"])
        self.assertIn("CAPITAL-FREE GROWTH", res["roiic_status"])

    def test_multiple_neutral_per_share_dollar_test_with_buybacks_and_pe_expansion(self):
        # Buybacks shrink share count (so per-share EPS grows faster than aggregate earnings),
        # while PE simultaneously expands 20x -> 30x (+50%).
        # Raw per-share $1 test is inflated by PE expansion; constant-PE per-share isolates true compounding.
        with redirect_stdout(io.StringIO()):
            res = CA.dollar_test_and_roiic(
                years=5,
                start_mcap="2000",
                end_mcap="3300",
                cum_net_income="500",
                cum_dividends="100",
                cum_buybacks="350",
                cum_sbc="50",
                start_earnings="100",
                end_earnings="110",
                start_price="100",
                end_price="198",
                cum_retained_eps="25",
            )
        # Start PE = 20x, End PE = 30x -> constant-PE end price = 198 * (20/30) = 132
        # Fundamental per-share $1 test = (132 - 100) / 25 = 1.28 (PASS, not STRONG PASS!)
        self.assertEqual(Decimal(res["per_share_dollar_test"]), Decimal("3.92"))
        self.assertEqual(Decimal(res["fundamental_per_share_dollar_test"]), Decimal("1.28"))
        self.assertTrue(res["dollar_test_verdict"].startswith("PASS (1.28"))


class TestBuybackAudit(unittest.TestCase):

    def test_counter_cyclical_cannibal(self):
        # Bought heavily at low PE (12x) and little at high PE (25x); real share count shrank 20%
        records = [
            {"year": 2021, "buybacks": 10, "sbc": 2, "shares_start": 10.0, "shares_end": 9.9, "avg_price": 100, "avg_pe": 25},
            {"year": 2022, "buybacks": 60, "sbc": 2, "shares_start": 9.9, "shares_end": 8.8, "avg_price": 60, "avg_pe": 12},
            {"year": 2023, "buybacks": 50, "sbc": 2, "shares_start": 8.8, "shares_end": 8.0, "avg_price": 70, "avg_pe": 14},
        ]
        with redirect_stdout(io.StringIO()):
            res = CA.buyback_quality_audit(
                records, current_price="120", market_cap="960", currency="USD", unit="B"
            )
        self.assertEqual(Decimal(res["cumulative_buybacks"]), Decimal("120"))
        self.assertEqual(Decimal(res["cumulative_sbc"]), Decimal("6"))
        self.assertEqual(Decimal(res["sbc_absorption_ratio"]), Decimal("0.05"))
        self.assertEqual(Decimal(res["total_share_change_pct"]), Decimal("-0.2"))
        self.assertIn("COUNTER-CYCLICAL", res["timing_verdict"])
        self.assertIn("VALUE-CREATING CANNIBAL", res["verdict"])
        self.assertGreater(Decimal(res["buyback_roi_vs_current"]), Decimal("0"))

    def test_pro_cyclical_sbc_mopup(self):
        records = [
            {"year": 2021, "buybacks": 40, "sbc": 35, "shares_start": 10.0, "shares_end": 10.1, "avg_price": 200, "avg_pe": 40},
            {"year": 2022, "buybacks": 5, "sbc": 35, "shares_start": 10.1, "shares_end": 10.3, "avg_price": 80, "avg_pe": 16},
            {"year": 2023, "buybacks": 35, "sbc": 30, "shares_start": 10.3, "shares_end": 10.4, "avg_price": 180, "avg_pe": 36},
        ]
        with redirect_stdout(io.StringIO()):
            res = CA.buyback_quality_audit(records, current_price="120", currency="USD", unit="B")
        self.assertIn("PRO-CYCLICAL", res["timing_verdict"])
        self.assertIn("NET DILUTER", res["verdict"])
        self.assertLess(Decimal(res["buyback_roi_vs_current"]), Decimal("0"))


class TestPreReleaseAuditAndCLI(unittest.TestCase):

    def test_audit_passes_and_rejects_with_exit_codes(self):
        ok = _run_cli([
            "audit", "--years", "5", "--currency", "USD",
            "--maint-capex", "10", "--total-capex", "18", "--da", "12",
            "--sbc-mode", "both-reconciled", "--cash-split-verified",
        ])
        self.assertEqual(ok.returncode, 0, ok.stderr.decode("utf-8", "replace"))
        self.assertIn("PASS", ok.stdout.decode("utf-8", "replace"))

        bad = _run_cli([
            "audit", "--years", "3", "--currency", "USD",
            "--maint-capex", "2", "--total-capex", "18", "--da", "12",
            "--sbc-mode", "ocf-ignored",
        ])
        self.assertEqual(bad.returncode, 1)
        out = bad.stdout.decode("utf-8", "replace")
        self.assertIn("CA1 [FAIL]", out)
        self.assertIn("CA2 [FAIL]", out)
        self.assertIn("CA3 [FAIL]", out)
        self.assertIn("CA4 [FAIL]", out)

    def test_gbk_console_survival(self):
        """Ensure Unicode status icons (✅/⚠️/❌) never crash under Windows GBK."""
        proc = _run_cli([
            "owner-earnings", "--net-income", "100", "--da", "20",
            "--maint-capex", "5", "--total-capex", "25",
            "--ocf", "180", "--sbc", "10", "--market-cap", "1500",
            "--currency", "CNY", "--unit", "亿",
        ], encoding="gbk")
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
        self.assertNotIn(b"UnicodeEncodeError", proc.stderr)

    def test_json_output_parseable(self):
        proc = _run_cli([
            "owner-earnings", "--net-income", "100", "--da", "12",
            "--maint-capex", "10", "--market-cap", "1000", "--json",
        ])
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
        data = json.loads(proc.stdout.decode("utf-8"))
        self.assertEqual(Decimal(data["method_a_owner_earnings"]), Decimal("102"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
