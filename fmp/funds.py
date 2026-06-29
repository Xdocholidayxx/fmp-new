"""ETF and mutual fund endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def etf_holdings(symbol: str) -> list[dict[str, Any]]:
    """Fetch the detailed holdings breakdown for an ETF or mutual fund."""
    return get("etf/holdings", {"symbol": symbol})


def etf_info(symbol: str) -> list[dict[str, Any]]:
    """Fetch general information for an ETF or mutual fund."""
    return get("etf/info", {"symbol": symbol})


def etf_country_weightings(symbol: str) -> list[dict[str, Any]]:
    """Fetch the country allocation breakdown for an ETF or mutual fund."""
    return get("etf/country-weightings", {"symbol": symbol})


def etf_asset_exposure(symbol: str) -> list[dict[str, Any]]:
    """Fetch the ETFs that hold a specific asset."""
    return get("etf/asset-exposure", {"symbol": symbol})


def etf_sector_weightings(symbol: str) -> list[dict[str, Any]]:
    """Fetch the sector allocation breakdown for an ETF."""
    return get("etf/sector-weightings", {"symbol": symbol})


def fund_disclosure_holders_latest(symbol: str) -> list[dict[str, Any]]:
    """Fetch the latest mutual fund and ETF disclosure holders for a symbol."""
    return get("funds/disclosure-holders-latest", {"symbol": symbol})


def fund_disclosure(
    symbol: str,
    year: int | str,
    quarter: int | str,
    *,
    cik: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch mutual fund disclosures for a symbol, year, and quarter."""
    params: dict[str, str] = {
        "symbol": symbol,
        "year": str(year),
        "quarter": str(quarter),
    }
    if cik is not None:
        params["cik"] = cik
    return get("funds/disclosure", params)


def fund_disclosure_holders_search(name: str) -> list[dict[str, Any]]:
    """Search mutual fund and ETF disclosures by fund name."""
    return get("funds/disclosure-holders-search", {"name": name})


def fund_disclosure_dates(
    symbol: str, *, cik: str | None = None
) -> list[dict[str, Any]]:
    """Fetch the available disclosure filing dates for a fund or ETF."""
    params: dict[str, str] = {"symbol": symbol}
    if cik is not None:
        params["cik"] = cik
    return get("funds/disclosure-dates", params)
