"""Fault injection through the real Tushare client, registered steps and storage."""

import json
from datetime import date
from functools import partial

import httpx
import polars as pl
import pytest

from cnequity.config import Config
from cnequity.domain.tushare_etf import FIELDS
from cnequity.orchestrator.outcomes import SourcePayloadError, SourceUnavailableError
from cnequity.orchestrator.registry import get_step
from cnequity.run_scope import set_backfill
from cnequity.sources.tushare import TushareClient
from cnequity.steps import tushare_pages
from cnequity.storage.raw_archive import RawPayloadArchive

DAY = date(2024, 7, 25)
TABLE = "ts_fund_daily"


@pytest.fixture
def gateway(tmp_path, monkeypatch):
    cfg = Config(
        data_root=tmp_path,
        sources={"tushare": True},
        source_intervals={"tushare": 0},
        tushare_token="offline-testing-credential",
        max_retries=3,
        retry_backoff_seconds=1,
        tushare_session_page_size=2,
        raw_archive_datasets=[TABLE],
    )
    cfg.staging_root.mkdir(parents=True)
    replies, calls, delays = [], [], []

    def respond(request):
        calls.append(json.loads(request.content)["params"])
        result = replies.pop(0)
        if isinstance(result, Exception):
            raise result
        if isinstance(result, httpx.Response):
            return result
        return httpx.Response(200, json=result)

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
        monkeypatch.setattr(
            tushare_pages, "TushareClient", partial(TushareClient, client=http, sleep=delays.append)
        )
        yield cfg, replies, calls, delays


def row(n=1, day="20240725"):
    return [f"51{n:04d}.SH", day] + [1.0] * 9


def page(*rows):
    return {
        "code": 0,
        "api_name": "fund_daily",
        "count": len(rows),
        "data": {"fields": list(FIELDS["fund_daily"]), "items": list(rows)},
    }


def run(cfg, name="fault"):
    return get_step(TABLE).fn(cfg, DAY, name, {})


def assert_clean(cfg):
    assert not list(cfg.staging_root.rglob("*.parquet"))
    assert not list(RawPayloadArchive(cfg.meta_root).records(TABLE))


def test_timeout_and_200_business_error_resume_only_the_failed_page(gateway):
    cfg, replies, calls, delays = gateway
    replies.extend(
        [page(row(), row(2)), httpx.ReadTimeout("timeout"), {"code": "503"}, page(row(3))]
    )
    assert run(cfg)["rows_written"] == 3
    assert [p["offset"] for p in calls] == [0, 2, 2, 2]
    assert 1 <= delays[0] <= 1.25 and 2 <= delays[1] <= 2.5
    assert len(list(RawPayloadArchive(cfg.meta_root).records(TABLE))) == 2


def test_http_retry_after_and_broken_json_share_budget(gateway):
    cfg, replies, calls, delays = gateway
    replies.extend(
        [
            httpx.Response(503, headers={"Retry-After": "8"}),
            httpx.Response(200, content=b'{"code":'),
            page(row()),
        ]
    )
    assert run(cfg)["rows_written"] == 1
    assert len(calls) == 3 and delays[0] == 8


def test_exhaustion_discards_earlier_pages_and_preserves_existing_batch(gateway):
    cfg, replies, calls, delays = gateway
    replies.extend([page(row(), row(2)), {"code": 502}, {"code": "504"}, {"code": 503}])
    with pytest.raises(SourceUnavailableError):
        run(cfg)
    assert len(calls) == 4 and len(delays) == 2
    assert_clean(cfg)
    replies.append(page(row()))
    assert run(cfg, "clean")["rows_written"] == 1
    file = next(cfg.staging_root.rglob("*.parquet"))
    before = file.read_bytes()
    replies.extend([httpx.ConnectTimeout("down") for _ in range(3)])
    with pytest.raises(httpx.ConnectTimeout):
        run(cfg, "down")
    assert list(cfg.staging_root.rglob("*.parquet")) == [file]
    assert file.read_bytes() == before


@pytest.mark.parametrize(
    "patch",
    [
        {"code": False},
        {"api_name": "daily"},
        {"count": 20},
        {"meta": {"stale": True}},
        {"meta": {"scope_complete": False}},
        {"meta": {"partial": True}},
        {"meta": {"official_page": {"api": "income"}}},
        {"truncated": True},
        {"data": {"items": [], "fields": []}},
        {"data": {"items": [[1, 2]], "fields": ["a", "a"]}},
        {"data": {"items": [[1]], "fields": ["a", "b"]}},
        {"data": {"fields": list(FIELDS["fund_daily"]), "items": [row()], "has_more": True}},
    ],
)
def test_bad_success_envelopes_are_never_archived_or_retried(gateway, patch):
    cfg, replies, calls, delays = gateway
    replies.extend([page(row(), row(2)), page(row(3)) | patch])
    with pytest.raises(SourcePayloadError):
        run(cfg)
    assert len(calls) == 2 and not delays
    assert_clean(cfg)


@pytest.mark.parametrize(
    "column,invalid", [("high", 0.7), ("low", 1.2), ("open", None), ("close", -2), ("vol", -1)]
)
def test_one_bad_quote_blocks_the_whole_batch(gateway, column, invalid):
    cfg, replies, _, _ = gateway
    bad = row(3)
    bad[list(FIELDS["fund_daily"]).index(column)] = invalid
    replies.extend([page(row(), row(2)), page(bad)])
    with pytest.raises(SourcePayloadError):
        run(cfg)
    assert_clean(cfg)


def test_backfill_does_not_settle_corrupt_day_and_preserves_its_neighbors(gateway, monkeypatch):
    cfg, replies, _, _ = gateway
    start = date(2024, 7, 23)
    set_backfill(cfg, active=True, start=start, end=DAY, redo="all")
    monkeypatch.setattr(
        "cnequity.steps.common.list_trading_dates", lambda *args: [start, date(2024, 7, 24), DAY]
    )
    replies.extend([page(row(day="20240723")), page(row(day="20240722")), page(row())])
    result = run(cfg)
    assert result["coverage_status"] == "partial" and result["rows_written"] == 2
    frame = pl.read_parquet(list(cfg.staging_root.rglob("*.parquet")), hive_partitioning=False)
    assert set(frame["trade_date"]) == {start, DAY}
    assert len(list(RawPayloadArchive(cfg.meta_root).records(TABLE))) == 2


def test_long_outage_defers_unrequested_dates(gateway, monkeypatch):
    cfg, replies, calls, _ = gateway
    cfg.max_retries = 1
    days = [date(2024, 7, n) for n in (18, 19, 22, 23, 24, 25)]
    set_backfill(cfg, active=True, start=days[0], end=DAY, redo="all")
    monkeypatch.setattr("cnequity.steps.common.list_trading_dates", lambda *args: days)
    replies.extend([page(row(day="20240718")), {"code": 503}, {"code": 503}, {"code": 503}])
    result = run(cfg)
    assert len(calls) == 4
    assert result["days_deferred"] == 2 and result["failed_days"] == 3
    assert result["rows_written"] == 1 and result["coverage_status"] == "partial"
