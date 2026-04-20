"""Minimal HTTP client built on urllib (zero external dependencies)."""

from __future__ import annotations

import json
import urllib.request
import urllib.error
import urllib.parse
from typing import Any

from fmp._config import get_api_key
from fmp._exceptions import APIError

BASE_URL = "https://financialmodelingprep.com/stable"


def get(path: str, params: dict[str, str] | None = None) -> Any:
    """Send an authenticated GET request and return the decoded JSON response."""
    params = params or {}
    params["apikey"] = get_api_key()

    query = urllib.parse.urlencode(params)
    url = f"{BASE_URL}/{path}?{query}"

    req = urllib.request.Request(url)

    try:
        with urllib.request.urlopen(req) as resp:
            body = resp.read().decode()
    except urllib.error.HTTPError as exc:
        raise APIError(exc.code, exc.read().decode()) from exc

    return json.loads(body)
