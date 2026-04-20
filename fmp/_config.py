"""API key configuration."""

from __future__ import annotations

import os

_api_key: str | None = None

ENV_VAR = "FMP_API_KEY"


def set_api_key(key: str) -> None:
    """Set the API key used for all FMP requests."""
    global _api_key
    _api_key = key


def get_api_key() -> str:
    """Return the active API key.

    Resolution order:
      1. Value set via ``set_api_key()``
      2. ``FMP_API_KEY`` environment variable

    Raises ``AuthenticationError`` if neither is configured.
    """
    from fmp._exceptions import AuthenticationError

    key = _api_key or os.environ.get(ENV_VAR)
    if not key:
        raise AuthenticationError(
            f"No API key configured. Call fmp.set_api_key() or set the {ENV_VAR} environment variable."
        )
    return key
