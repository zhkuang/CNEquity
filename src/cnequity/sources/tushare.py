"""Shared Tushare Pro client: one endpoint, one token, paging and refusals.

Every Tushare-backed dataset goes through here, so the whole source stays
optional in one place: with no token (or ``[sources.tushare]`` disabled)
``tushare_enabled`` is false and nothing sends a request. The endpoint is
``[sources.tushare].api_url`` (default ``api.tushare.pro``); any server that
speaks the same protocol works, and its rows are still Tushare's, stamped
``tushare``. Requests POST to ``{api_url}`` itself with ``api_name`` in the
body, the official protocol. The path form ``{api_url}/{api_name}`` answers a
bare 404 for a valid token; a bad token is refused before that, which is why
the path form once looked like it worked.

Transport failures and temporary service errors, including those inside
HTTP 200 responses, share a bounded retry budget. Rate refusals activate
the source cooldown. Data validation and storage are never retried as HTTP.
"""

from __future__ import annotations

import hashlib
import json
import logging
import math
import random
import time
from collections.abc import Callable, Mapping
from datetime import datetime, timezone

import httpx
import polars as pl

from equitylake_core.files import write_json_atomic
from equitylake_core.http_policy import (
    SourceCoolingDown,
    record_business_refusal,
    record_http_response,
    record_request_event,
    retry_after_seconds,
)
from equitylake_core.rate_limit import source_request

__all__ = [
    "SOURCE",
    "TUSHARE_API_URL",
    "TushareClient",
    "TushareNotConfigured",
    "TusharePermissionDenied",
    "TusharePaginationError",
    "TushareQuotaExhausted",
    "TushareRefused",
    "api_url",
    "cached_permissions",
    "probe_permissions",
    "request_page",
    "tushare_enabled",
]

logger = logging.getLogger(__name__)

SOURCE = "tushare"
TUSHARE_API_URL = "https://api.tushare.pro"
# Official limits vary by endpoint; some servers cap every call at 3,000 rows.
DEFAULT_PAGE_SIZE = 2000
DEFAULT_MAX_PAGES = 1000
_PERMISSION_CACHE_SECONDS = 7 * 86400
_RATE_MARKERS = ("频繁", "限流", "每分钟", "频率", "超限", "rate limit", "too many requests")
_PERMISSION_MARKERS = ("权限", "积分", "permission")
_DAILY_QUOTA_MARKERS = ("次/天", "每天", "per day")
_INVALID_TOKEN_CODE = 40101
_PERMISSION_CODE = 40203


class TushareNotConfigured(RuntimeError):
    """``[sources.tushare]`` is disabled or has no token."""


class TusharePaginationError(RuntimeError):
    """An ambiguous or truncated page must never settle the requested scope."""

    reason_code = "source_payload_invalid"


class TushareRefused(RuntimeError):
    """A deterministic business refusal (bad token, bad parameters)."""

    reason_code = "configuration_error"

    def __init__(self, api: str, code: object, message: str):
        super().__init__(f"tushare {api} refused ({code}): {message}")
        self.api = api
        self.code = code
        self.message = message


class TusharePermissionDenied(TushareRefused):
    """The token's points or purchases do not cover this endpoint."""


class TushareQuotaExhausted(TushareRefused):
    """A per-endpoint daily quota is used up (stk_mins: 2 calls a day).

    Unlike a per-minute rate refusal it says nothing about other endpoints,
    so the source is not cooled down; the caller retries tomorrow.
    """


def api_url(config) -> str:
    url = getattr(config, "tushare_api_url", None) if config is not None else None
    return (str(url).strip().rstrip("/") if url else "") or TUSHARE_API_URL


def tushare_enabled(config) -> bool:
    """True only when the source is switched on and a token is configured."""
    from cnequity.domain.datasets import keyed_source_ready

    return keyed_source_ready("tushare", config)


def _is_permission(code: object, message: str) -> bool:
    return code in (_PERMISSION_CODE, str(_PERMISSION_CODE)) or any(
        marker in message.lower() for marker in _PERMISSION_MARKERS
    )


class TushareClient:
    """Query Tushare endpoints as DataFrames. Use as a context manager."""

    def __init__(
        self,
        config,
        *,
        client: httpx.Client | None = None,
        sleep: Callable[[float], None] = time.sleep,
        on_page: Callable[[Mapping, httpx.Response, dict], None] | None = None,
    ):
        if not tushare_enabled(config):
            raise TushareNotConfigured(
                "Tushare needs [sources.tushare] enabled and TUSHARE_TOKEN or token_file"
            )
        self.config = config
        self.url = api_url(config)
        self._token = str(config.tushare_token).strip()
        self._own = client is None
        self._client = client or httpx.Client(
            timeout=float(getattr(config, "tushare_timeout_sec", 30.0))
        )
        self._sleep = sleep
        self._on_page = on_page

    def __enter__(self) -> TushareClient:
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    def close(self) -> None:
        if self._own:
            self._client.close()

    def rows(
        self, api: str, params: Mapping | None = None, fields: str = ""
    ) -> tuple[list[str], list[list]]:
        """One validated response. Never reissue a request on a capture failure."""
        payload = {
            "api_name": api,
            "token": self._token,
            "params": dict(params or {}),
            "fields": fields,
        }
        response, body = request_page(self._client, self.url, payload, self.config, self._sleep)
        if self._on_page is not None:
            self._on_page({**payload["params"], "fields": fields}, response, body)
        return body["data"]["fields"], body["data"]["items"]

    def all_rows(
        self,
        api: str,
        params: Mapping | None = None,
        fields: str = "",
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        max_pages: int = DEFAULT_MAX_PAGES,
    ) -> tuple[list[str], list[list]]:
        """Every page of one query; a short page ends it.

        A page that comes back exactly full past ``max_pages`` raises rather
        than returning a silently truncated result, and so do pages whose
        field lists disagree.
        """
        if page_size < 1 or max_pages < 1:
            raise ValueError("positive Tushare page size and page count required")
        seen = set()
        names: list[str] | None = None
        items: list[list] = []
        for page in range(max_pages):
            page_names, page_items = self.rows(
                api, {**(params or {}), "limit": page_size, "offset": page * page_size}, fields
            )
            if names is None:
                names = page_names
            elif page_names != names:
                raise ValueError(f"tushare {api}: fields changed between pages")
            if page_items:
                first = tuple(page_items[0])
                if first in seen:
                    raise TusharePaginationError(f"tushare {api}: pagination page repeated")
                seen.add(first)
            items.extend(page_items)
            if len(page_items) < page_size:
                break
        else:
            raise TusharePaginationError(f"tushare {api}: pagination exceeded {max_pages} pages")
        return names or [], items

    def query(self, api: str, params: Mapping | None = None, fields: str = "") -> pl.DataFrame:
        """One call as a DataFrame. Columns keep the source's names."""
        return _frame(*self.rows(api, params, fields))

    def query_all(
        self,
        api: str,
        params: Mapping | None = None,
        fields: str = "",
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        max_pages: int = DEFAULT_MAX_PAGES,
    ) -> pl.DataFrame:
        """``all_rows`` as one DataFrame, typed over every page at once."""
        return _frame(*self.all_rows(api, params, fields, page_size=page_size, max_pages=max_pages))


def _refusal(api: str, code, body: dict, config, token: str) -> TushareRefused:
    message = str(body.get("msg") or body.get("message") or "").replace(token, "[redacted]")
    if any(marker in message.lower() for marker in _DAILY_QUOTA_MARKERS):
        raise TushareQuotaExhausted(api, code, message)
    if str(code) == "429" or any(marker in message.lower() for marker in _RATE_MARKERS):
        record_business_refusal(config, SOURCE, kind="business_rate_limit")
        raise SourceCoolingDown(f"tushare {api}: provider rate-limit response")
    if _is_permission(code, message):
        raise TusharePermissionDenied(api, code, message)
    error = TushareRefused(api, code, message)
    if str(code) not in {"408", "500", "502", "503", "504"}:
        raise error
    error.reason_code = "source_unavailable"
    return error


def request_page(client, url, payload, config, sleep):
    """Share one retry budget across HTTP and provider errors, including BJ ST."""
    api = payload.get("api_name", "unknown")
    token = payload["token"]
    attempts = max(1, int(getattr(config, "max_retries", 1)))
    backoff = max(0.0, float(getattr(config, "retry_backoff_seconds", 0)))
    for attempt in range(attempts):
        retry_after = 0.0
        try:
            with source_request(config, SOURCE):
                if attempt:
                    record_request_event(config, SOURCE, "retry")
                response = client.post(url, json=payload)
                record_http_response(config, SOURCE, response)
                response.raise_for_status()
                body = response.json()
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            if status == 429:
                raise SourceCoolingDown("tushare: HTTP 429 rate-limit response") from exc
            if status != 408 and not 500 <= status < 600:
                raise
            retry_after = retry_after_seconds(exc.response.headers.get("Retry-After", ""))
            last_error = exc
        except (httpx.RequestError, ValueError) as exc:
            last_error = exc
        else:
            if not isinstance(body, dict) or type(body.get("code")) not in (int, str):
                raise ValueError(f"tushare {api}: invalid response envelope")
            code = body["code"]
            if code in (0, "0"):
                if token and token.encode() in getattr(response, "content", b""):
                    raise ValueError(f"tushare {api}: response echoed the credential")
                _validate_page(api, payload.get("params", {}), body)
                return response, body
            last_error = _refusal(api, code, body, config, token)
            retry_after = (
                retry_after_seconds(response.headers.get("Retry-After", ""))
                if hasattr(response, "headers")
                else 0.0
            )
        if attempt + 1 == attempts or retry_after > 60:
            raise last_error
        # Jitter prevents simultaneous workers hitting a recovering relay together.
        delay = min(60.0, backoff * 2 ** min(attempt, 10))
        sleep(max(retry_after, min(60.0, delay + random.uniform(0, delay / 4))))
    raise AssertionError("unreachable")


def _validate_page(api: str, params: Mapping, body: dict) -> None:
    if body.get("api_name", api) != api:
        raise ValueError(f"tushare {api}: response belongs to another endpoint")
    meta = body.get("meta", {})
    if not isinstance(meta, dict):
        raise ValueError(f"tushare {api}: invalid response metadata")
    official = meta.get("official_page", {})
    if not isinstance(official, dict) or official.get("api", api) != api:
        raise ValueError(f"tushare {api}: wrong endpoint metadata")
    fields, items = _rows(api, body)
    data = body["data"]
    for info in (body, meta, data):
        if info.get("stale", False) is not False or info.get("scope_complete", True) is not True:
            raise ValueError(f"tushare {api}: stale or incomplete response")
        if info.get("partial", False) is not False or info.get("truncated", False) is not False:
            raise ValueError(f"tushare {api}: partial or truncated response")
        if "has_more" in info and type(info["has_more"]) is not bool:
            raise ValueError(f"tushare {api}: invalid pagination flag")
    if not fields:
        raise ValueError(f"tushare {api}: empty response fields")
    count = body.get("count", len(items))
    if type(count) is not int or count != len(items):
        raise ValueError(f"tushare {api}: response count mismatch")
    limit = params.get("limit")
    more = any(info.get("has_more") for info in (body, meta, data))
    if (limit is not None and len(items) > limit) or (more and len(items) != limit):
        raise ValueError(f"tushare {api}: inconsistent pagination")
    if params.get("offset") and meta.get("pagination_applied") is False:
        raise ValueError(f"tushare {api}: ignored pagination offset")


def _rows(api: str, body: dict) -> tuple[list[str], list[list]]:
    data = body.get("data")
    if not isinstance(data, dict):
        raise ValueError(f"tushare {api}: response has no data object")
    fields, items = data.get("fields"), data.get("items")
    if not isinstance(fields, list) or not isinstance(items, list):
        raise ValueError(f"tushare {api}: response has invalid fields/items")
    if any(not isinstance(k, str) or not k.strip() for k in fields) or len(set(fields)) != len(
        fields
    ):
        raise ValueError(f"tushare {api}: duplicate or invalid fields")
    for item in items:
        if not isinstance(item, list) or len(item) != len(fields):
            raise ValueError(f"tushare {api}: response contains a malformed row")
        if any(
            isinstance(x, (list, dict)) or (isinstance(x, float) and not math.isfinite(x))
            for x in item
        ):
            raise ValueError(f"tushare {api}: invalid cell")
    return fields, items


def _frame(names: list[str], items: list[list]) -> pl.DataFrame:
    if not items:
        return pl.DataFrame(schema=dict.fromkeys(names, pl.Utf8))
    return pl.DataFrame(items, schema=names, orient="row", infer_schema_length=None, strict=False)


def _permission_path(config):
    token_key = hashlib.sha256(str(config.tushare_token).strip().encode()).hexdigest()[:16]
    return config.meta_root / "tushare" / "permissions" / f"{token_key}.json"


def _cached_entries(config) -> dict:
    path = _permission_path(config)
    try:
        cached = json.loads(path.read_text()) if path.exists() else {}
    except (OSError, ValueError):
        cached = {}
    return dict(cached.get("endpoints", {})) if cached.get("url") == api_url(config) else {}


def cached_permissions(config) -> dict[str, str]:
    """The last probe's result per endpoint, without any request."""
    if not tushare_enabled(config):
        return {}
    return {api: entry["status"] for api, entry in sorted(_cached_entries(config).items())}


def probe_permissions(
    config,
    probes: Mapping[str, Mapping],
    *,
    client: TushareClient | None = None,
    now: Callable[[], float] = time.time,
) -> dict[str, str]:
    """Which endpoints this token may call: ``ok``, ``denied`` or ``error: …``.

    Results are cached per token and endpoint for a week under
    ``meta/tushare/permissions/``, so a daily run does not spend calls
    rediscovering what the account was sold. A probe uses the smallest
    query the caller supplies. A cooling-down source stops the probe, keeping
    what was learned before it.
    """
    if not tushare_enabled(config):
        return {}
    path = _permission_path(config)
    entries = _cached_entries(config)
    fresh = {
        api: entry
        for api, entry in entries.items()
        if now() - float(entry.get("checked_at", 0)) < _PERMISSION_CACHE_SECONDS
    }
    missing = [api for api in probes if api not in fresh]
    if missing:
        own = client is None
        client = client or TushareClient(config)
        try:
            for api in missing:
                try:
                    client.query(api, {**probes[api], "limit": 1})
                    status = "ok"
                except TusharePermissionDenied:
                    status = "denied"
                except TushareQuotaExhausted:
                    status = "ok"
                except TushareRefused as exc:
                    status = f"error: {exc.code} {exc.message}"
                fresh[api] = {"status": status, "checked_at": now()}
        finally:
            if own:
                client.close()
            write_json_atomic(
                path,
                {
                    "url": api_url(config),
                    "updated_at": datetime.now(timezone.utc).isoformat(),
                    "endpoints": fresh,
                },
                indent=2,
            )
    return {api: fresh[api]["status"] for api in probes}
