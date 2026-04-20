"""Company information endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


# ── Profiles ──────────────────────────────────────────────────────────


def profile(symbol: str) -> list[dict[str, Any]]:
    """Fetch a detailed company profile by ticker symbol."""
    return get("profile", {"symbol": symbol})


def profile_by_cik(cik: str) -> list[dict[str, Any]]:
    """Fetch a detailed company profile by CIK number."""
    return get("profile-cik", {"cik": cik})


# ── Corporate details ────────────────────────────────────────────────


def company_notes(symbol: str) -> list[dict[str, Any]]:
    """Fetch notes (debt instruments) issued by a company."""
    return get("company-notes", {"symbol": symbol})


def stock_peers(symbol: str) -> list[dict[str, Any]]:
    """Fetch peer companies in the same sector and market-cap range."""
    return get("stock-peers", {"symbol": symbol})


def key_executives(symbol: str) -> list[dict[str, Any]]:
    """Fetch key executives for a company."""
    return get("key-executives", {"symbol": symbol})


# ── Employee data ────────────────────────────────────────────────────


def employee_count(symbol: str, *, limit: int | None = None) -> list[dict[str, Any]]:
    """Fetch the most recent employee count filing(s) for a company."""
    params: dict[str, str] = {"symbol": symbol}
    if limit is not None:
        params["limit"] = str(limit)
    return get("employee-count", params)


def historical_employee_count(
    symbol: str, *, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch historical employee count data across reporting periods."""
    params: dict[str, str] = {"symbol": symbol}
    if limit is not None:
        params["limit"] = str(limit)
    return get("historical-employee-count", params)


# ── Market capitalisation ────────────────────────────────────────────


def market_cap(symbol: str) -> list[dict[str, Any]]:
    """Fetch the current market capitalisation for a company."""
    return get("market-capitalization", {"symbol": symbol})


def market_cap_batch(symbols: str | list[str]) -> list[dict[str, Any]]:
    """Fetch market capitalisation for multiple companies at once."""
    if isinstance(symbols, list):
        symbols = ",".join(symbols)
    return get("market-capitalization-batch", {"symbols": symbols})


def historical_market_cap(
    symbol: str,
    *,
    limit: int | None = None,
    from_date: str | None = None,
    to_date: str | None = None,
) -> list[dict[str, Any]]:
    """Fetch historical market capitalisation data.

    Args:
        symbol: Ticker symbol.
        limit: Max number of records (up to 5000).
        from_date: Start date (YYYY-MM-DD).
        to_date: End date (YYYY-MM-DD).
    """
    params: dict[str, str] = {"symbol": symbol}
    if limit is not None:
        params["limit"] = str(limit)
    if from_date is not None:
        params["from"] = from_date
    if to_date is not None:
        params["to"] = to_date
    return get("historical-market-capitalization", params)


# ── Shares float ─────────────────────────────────────────────────────


def shares_float(symbol: str) -> list[dict[str, Any]]:
    """Fetch share float and liquidity data for a company."""
    return get("shares-float", {"symbol": symbol})


def shares_float_all(
    *, page: int | None = None, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch share float data for all available companies."""
    params: dict[str, str] = {}
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("shares-float-all", params)


# ── Delisted companies ───────────────────────────────────────────────


def delisted_companies(
    *, page: int | None = None, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch companies that have been delisted from US exchanges."""
    params: dict[str, str] = {}
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("delisted-companies", params)


# ── Mergers & Acquisitions ───────────────────────────────────────────


def mergers_acquisitions_latest(
    *, page: int | None = None, limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetch the latest mergers and acquisitions filings."""
    params: dict[str, str] = {}
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("mergers-acquisitions-latest", params)


def mergers_acquisitions_search(name: str) -> list[dict[str, Any]]:
    """Search mergers and acquisitions by company name."""
    return get("mergers-acquisitions-search", {"name": name})


# ── Executive compensation ───────────────────────────────────────────


def executive_compensation(symbol: str) -> list[dict[str, Any]]:
    """Fetch executive compensation data for a company."""
    return get("governance-executive-compensation", {"symbol": symbol})


def executive_compensation_benchmark(
    *, year: str | None = None
) -> list[dict[str, Any]]:
    """Fetch average executive compensation by industry.

    Args:
        year: Filter by year (e.g. ``"2024"``).
    """
    params: dict[str, str] = {}
    if year is not None:
        params["year"] = year
    return get("executive-compensation-benchmark", params)
