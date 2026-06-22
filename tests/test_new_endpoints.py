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

    def test_new_endpoints_are_exported(self) -> None:
        for name in (
            "treasury_rates",
            "sector_performance_snapshot",
            "stock_news",
            "economic_indicators",
            "economic_calendar",
            "market_risk_premium",
        ):
            with self.subTest(name=name):
                self.assertIn(name, fmp.__all__)
                self.assertTrue(callable(getattr(fmp, name)))


if __name__ == "__main__":
    unittest.main()
