"""News endpoints."""

from __future__ import annotations

from typing import Any

from fmp._client import get


def stock_news(
    symbols: str | list[str],
    *,
    from_date: str | None = None,
    to_date: str | None = None,
    page: int | None = None,
    limit: int | None = None,
) -> list[dict[str, Any]]:
    """Search stock news for one or more symbols."""
    if isinstance(symbols, list):
        symbols = ",".join(symbols)

    params: dict[str, str] = {"symbols": symbols}
    if from_date is not None:
        params["from"] = from_date
    if to_date is not None:
        params["to"] = to_date
    if page is not None:
        params["page"] = str(page)
    if limit is not None:
        params["limit"] = str(limit)
    return get("news/stock", params)
