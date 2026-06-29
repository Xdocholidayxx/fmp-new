from __future__ import annotations

import unittest
from unittest.mock import patch

import fmp


class NewEndpointTests(unittest.TestCase):
    def test_treasury_rates_params(self) -> None:
        with patch("fmp.economics.get", return_value=[]) as get:
            self.assertEqual(
                fmp.treasury_rates(
                    from_date="2026-01-01",
                    to_date="2026-01-31",
                ),
                [],
            )

        get.assert_called_once_with(
            "treasury-rates",
            {"from": "2026-01-01", "to": "2026-01-31"},
        )

    def test_sector_performance_snapshot_params(self) -> None:
        with patch("fmp.market.get", return_value=[]) as get:
            self.assertEqual(
                fmp.sector_performance_snapshot(
                    "2026-01-02",
                    exchange="NASDAQ",
                    sector="Technology",
                ),
                [],
            )

        get.assert_called_once_with(
            "sector-performance-snapshot",
            {
                "date": "2026-01-02",
                "exchange": "NASDAQ",
                "sector": "Technology",
            },
        )

    def test_stock_news_params(self) -> None:
        with patch("fmp.news.get", return_value=[]) as get:
            self.assertEqual(
                fmp.stock_news(
                    ["AAPL", "MSFT"],
                    from_date="2026-01-01",
                    to_date="2026-01-31",
                    page=2,
                    limit=50,
                ),
                [],
            )

        get.assert_called_once_with(
            "news/stock",
            {
                "symbols": "AAPL,MSFT",
                "from": "2026-01-01",
                "to": "2026-01-31",
                "page": "2",
                "limit": "50",
            },
        )

    def test_economic_indicators_params(self) -> None:
        with patch("fmp.economics.get", return_value=[]) as get:
            self.assertEqual(
                fmp.economic_indicators(
                    "GDP",
                    from_date="2026-01-01",
                    to_date="2026-01-31",
                ),
                [],
            )

        get.assert_called_once_with(
            "economic-indicators",
            {"name": "GDP", "from": "2026-01-01", "to": "2026-01-31"},
        )

    def test_economic_calendar_params(self) -> None:
        with patch("fmp.economics.get", return_value=[]) as get:
            self.assertEqual(
                fmp.economic_calendar(
                    country="US",
                    from_date="2026-01-01",
                    to_date="2026-01-31",
                ),
                [],
            )

        get.assert_called_once_with(
            "economic-calendar",
            {"country": "US", "from": "2026-01-01", "to": "2026-01-31"},
        )

    def test_market_risk_premium_path(self) -> None:
        with patch("fmp.economics.get", return_value=[]) as get:
            self.assertEqual(fmp.market_risk_premium(), [])

        get.assert_called_once_with("market-risk-premium")

    def test_etf_holdings_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(fmp.etf_holdings("SPY"), [])

        get.assert_called_once_with("etf/holdings", {"symbol": "SPY"})

    def test_etf_info_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(fmp.etf_info("SPY"), [])

        get.assert_called_once_with("etf/info", {"symbol": "SPY"})

    def test_etf_country_weightings_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(fmp.etf_country_weightings("SPY"), [])

        get.assert_called_once_with("etf/country-weightings", {"symbol": "SPY"})

    def test_etf_asset_exposure_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(fmp.etf_asset_exposure("AAPL"), [])

        get.assert_called_once_with("etf/asset-exposure", {"symbol": "AAPL"})

    def test_etf_sector_weightings_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(fmp.etf_sector_weightings("SPY"), [])

        get.assert_called_once_with("etf/sector-weightings", {"symbol": "SPY"})

    def test_fund_disclosure_holders_latest_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(fmp.fund_disclosure_holders_latest("AAPL"), [])

        get.assert_called_once_with(
            "funds/disclosure-holders-latest", {"symbol": "AAPL"}
        )

    def test_fund_disclosure_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(
                fmp.fund_disclosure(
                    "VWO",
                    2023,
                    4,
                    cik="0000857489",
                ),
                [],
            )

        get.assert_called_once_with(
            "funds/disclosure",
            {
                "symbol": "VWO",
                "year": "2023",
                "quarter": "4",
                "cik": "0000857489",
            },
        )

    def test_fund_disclosure_holders_search_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(
                fmp.fund_disclosure_holders_search(
                    "Federated Hermes Government Income Securities, Inc."
                ),
                [],
            )

        get.assert_called_once_with(
            "funds/disclosure-holders-search",
            {"name": "Federated Hermes Government Income Securities, Inc."},
        )

    def test_fund_disclosure_dates_params(self) -> None:
        with patch("fmp.funds.get", return_value=[]) as get:
            self.assertEqual(
                fmp.fund_disclosure_dates("VWO", cik="0000036405"),
                [],
            )

        get.assert_called_once_with(
            "funds/disclosure-dates",
            {"symbol": "VWO", "cik": "0000036405"},
        )

    def test_new_endpoints_are_exported(self) -> None:
        for name in (
            "treasury_rates",
            "sector_performance_snapshot",
            "stock_news",
            "economic_indicators",
            "economic_calendar",
            "market_risk_premium",
            "etf_holdings",
            "etf_info",
            "etf_country_weightings",
            "etf_asset_exposure",
            "etf_sector_weightings",
            "fund_disclosure_holders_latest",
            "fund_disclosure",
            "fund_disclosure_holders_search",
            "fund_disclosure_dates",
        ):
            with self.subTest(name=name):
                self.assertIn(name, fmp.__all__)
                self.assertTrue(callable(getattr(fmp, name)))


if __name__ == "__main__":
    unittest.main()
