"""Registered Tushare day steps through HTTP, evidence and staging. No network."""

import json
from datetime import date

import httpx
import polars as pl
import pytest

from cnequity.config import Config
from cnequity.domain.tushare_etf import FIELDS
from cnequity.orchestrator.outcomes import SourcePayloadError, SourceUnavailableError
from cnequity.orchestrator.registry import get_step
from cnequity.run_scope import set_backfill
from cnequity.steps import tushare_pages as pages
from cnequity.storage.raw_archive import RawArchiveError
from equitylake_core.http_policy import SourceCoolingDown

DAY = date(2024, 7, 25)
DATASET = "ts_fund_daily"


@pytest.fixture
def lake(tmp_path):
    cfg = Config(
        data_root=tmp_path,
        sources={"tushare": True},
        source_intervals={"tushare": 0},
        tushare_token="test-credential",
        raw_archive_datasets=[f"ts_{api}" for api in FIELDS],
    )
    cfg.staging_root.mkdir(parents=True)
    cfg.tushare_session_page_size = 2
    return cfg


def _run(cfg, monkeypatch, answer, api="fund_daily"):
    def post(self, url, *, json):
        assert json["fields"].split(",") == list(FIELDS[api])
        assert json["api_name"] == api
        params = json["params"]
        assert set(params) == {"trade_date", "limit", "offset"}
        rows, more = answer(params)
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={
                "code": 0,
                "data": {"fields": list(FIELDS[api]), "items": rows, "has_more": more},
            },
        )

    monkeypatch.setattr(httpx.Client, "post", post)
    return get_step(f"ts_{api}").fn(cfg, DAY, "run-etf", {})


def _bar(n, day="20240725"):
    return [f"51{n:04d}.SH", day] + [1.0] * 9


@pytest.mark.parametrize("size", [0, 3001])
def test_rejects_unsafe_page_size_before_sending(lake, monkeypatch, size):
    lake.tushare_session_page_size = size
    with pytest.raises(ValueError, match="session_page_size"):
        _run(lake, monkeypatch, lambda p: pytest.fail("unexpected HTTP"))


def test_exact_multiple_includes_empty_tail_and_keeps_only_public_request_fields(lake, monkeypatch):
    calls = []

    def page(params):
        calls.append(params["offset"])
        return ([], False) if params["offset"] else ([_bar(1), _bar(2)], True)

    result = _run(lake, monkeypatch, page)
    assert result["rows_written"] == 2 and calls == [0, 2]
    frame = pl.read_parquet(next(lake.staging_root.rglob("*.parquet")))
    assert frame["source"].unique().to_list() == ["tushare"]
    assert frame["fetched_at"].null_count() == 0
    meta = [path.read_text("utf8") for path in lake.meta_root.rglob("*.json")]
    assert not any(lake.tushare_token in s for s in meta)
    records = [json.loads(s) for s in meta if '"request_params"' in s]
    assert sorted(r["request_params"]["offset"] for r in records) == [0, 2]


@pytest.mark.parametrize("api", ["etf_sh_cons", "etf_sz_cons"])
def test_walk_stages_each_session_independently(lake, monkeypatch, api):
    set_backfill(lake, active=True, start=date(2024, 7, 24), end=DAY, redo="all")

    def page(params):
        code = "159996.SZ" if api == "etf_sz_cons" else "510050.SH"
        values = dict(trade_date=params["trade_date"], ts_code=code, con_code="XJ", qty=0)
        return [[values.get(field) for field in FIELDS[api]]], False

    result = _run(lake, monkeypatch, page, api)
    assert result["days_fetched"] == 2
    assert len(list(lake.staging_root.rglob("*.parquet"))) == 2


@pytest.mark.parametrize(
    ("tail", "more", "message"),
    [
        ([_bar(1), _bar(2)], True, "page repeated"),
        ([_bar(2)], False, "overlapping"),
        ([_bar(3)], True, "inconsistent pagination"),
        ([_bar(3, "20240724")], False, "trade_date"),
        ([["test-credential", "20240725"] + [1] * 9], False, "echoed"),
    ],
)
def test_bad_tail_never_publishes_a_partial_day(lake, monkeypatch, tail, more, message):
    with pytest.raises(SourcePayloadError, match=message):
        _run(
            lake, monkeypatch, lambda p: (tail, more) if p["offset"] else ([_bar(1), _bar(2)], True)
        )
    assert not list(lake.staging_root.rglob("*.parquet"))


def test_empty_result_and_missing_wire_receipt_leave_a_gap(lake, monkeypatch):
    with pytest.raises(SourceUnavailableError):
        _run(lake, monkeypatch, lambda p: ([], False))
    monkeypatch.setattr(pages, "archive_response", lambda *a, **kw: None)
    with pytest.raises(RawArchiveError):
        _run(lake, monkeypatch, lambda p: ([_bar(1)], False))
    assert not list(lake.staging_root.rglob("*.parquet"))


def test_missing_one_of_two_receipts_blocks_publication(lake, monkeypatch):
    archive = pages.archive_response

    def drop_tail(*args, **kwargs):
        if kwargs["pagination"]["offset"] == 0:
            archive(*args, **kwargs)

    monkeypatch.setattr(pages, "archive_response", drop_tail)
    with pytest.raises(RawArchiveError, match="missing page receipt"):
        _run(
            lake, monkeypatch, lambda p: ([], False) if p["offset"] else ([_bar(1), _bar(2)], True)
        )
    assert not list(lake.staging_root.rglob("*.parquet"))


@pytest.mark.parametrize(
    ("code", "error"), [(429, SourceCoolingDown), ("503", SourceUnavailableError)]
)
def test_gateway_business_failures_do_not_publish(lake, monkeypatch, code, error):
    def refused(self, url, **kwargs):
        return httpx.Response(200, request=httpx.Request("POST", url), json={"code": code})

    monkeypatch.setattr(httpx.Client, "post", refused)
    with pytest.raises(error):
        get_step(DATASET).fn(lake, DAY, "gateway", {})
    assert not list(lake.staging_root.rglob("*.parquet"))


def test_tokenless_step_skips_and_archive_can_be_disabled(lake, monkeypatch):
    lake.raw_archive_enabled = False
    assert _run(lake, monkeypatch, lambda p: ([_bar(1)], False))["rows_written"] == 1
    lake.tushare_token = ""
    assert _run(lake, monkeypatch, lambda p: pytest.fail("unexpected HTTP"))["status"] == "skipped"
