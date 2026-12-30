"""Offline HTTP through registered steps, including receipt verification and staging."""

from datetime import date
from functools import partial

import httpx
import polars as pl
import pytest

from cnequity.config import Config
from cnequity.datasets.tushare.scopes import period_token, previous_close
from cnequity.domain import market_time
from cnequity.domain.schemas import DATASET_SCHEMAS, PRIMARY_KEYS
from cnequity.domain.tushare_specs import SPECS
from cnequity.orchestrator.outcomes import SourcePayloadError, SourceUnavailableError
from cnequity.orchestrator.registry import get_step
from cnequity.run_scope import set_backfill

DAY = date(2024, 7, 25)


@pytest.fixture
def lake(tmp_path, monkeypatch):
    config = Config(
        data_root=tmp_path,
        sources={"tushare": True},
        source_intervals={"tushare": 0},
        tushare_token="test-only-token",
        tushare_session_page_size=2,
        tushare_index_codes=["000300.SH", "399006.SZ"],
        tushare_symbols={
            scope: ["000001.SZ"]
            for scope in ("stock", "etf", "bond", "hk", "us", "sw", "fx", "us_etf")
        },
        raw_archive_datasets=["ts_" + api for api in SPECS],
    )
    config.staging_root.mkdir(parents=True)
    monkeypatch.setattr(market_time, "shanghai_today", lambda: date(2026, 1, 5))
    return config


def _mock(monkeypatch, answer):
    def post(self, url, *, json):
        params = json["params"]
        api = json["api_name"]
        spec = SPECS[api]
        assert json["fields"] == (
            ",".join(spec.columns) if api in ("rt_k", "rt_etf_k") else spec.fields
        )
        names = (
            json["fields"].split(",")
            if json["fields"]
            else [k for k in spec.columns if k not in spec.inject]
        )
        rows = answer(api, params)
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={
                "code": 0,
                "data": {
                    "fields": names[::-1],
                    "items": [[row.get(n) for n in names[::-1]] for row in rows],
                },
            },
        )

    monkeypatch.setattr(httpx.Client, "post", post)
    monkeypatch.setattr(
        httpx,
        "Client",
        partial(
            httpx.Client,
            transport=httpx.MockTransport(lambda request: pytest.fail("unexpected transport")),
        ),
    )


@pytest.mark.parametrize("api", sorted(SPECS))
def test_declared_steps_write_registered_schema(lake, monkeypatch, api):
    spec = SPECS[api]
    calls = []
    expected = (
        date(2026, 1, 5)
        if spec.mode == "snapshot"
        else previous_close(spec.mode, DAY)
        if spec.periodic
        else DAY
    )

    def answer(name, p):
        assert name == api
        if spec.realtime:
            assert not {"offset", "limit"} & p.keys()
        else:
            assert p["offset"] == 0
        calls.append(p)
        if spec.mode == "snapshot":
            assert not {"as_of_date", "start_date", "end_date", "trade_date"} & p.keys()
        elif spec.mode in ("window", "index"):
            assert p["start_date"] == p["end_date"] == "20240725"
        elif spec.mode == "minute":
            assert (
                p["start_date"] == "2024-07-25 00:00:00" and p["end_date"] == "2024-07-25 23:59:59"
            )
        elif spec.periodic:
            marker = (
                period_token(spec.mode, expected)
                if spec.period_field
                else expected.strftime("%Y%m%d")
            )
            assert marker in p.values()
        elif api == "stk_nineturn":
            assert p["trade_date"] == "2024-07-25 00:00:00"
        else:
            assert p[spec.date_param or spec.date_col] == "20240725"
        if spec.mode == "index":
            assert (
                p["index_code" if name == "index_weight" else "ts_code"] in lake.tushare_index_codes
            )
        row = {
            k: p.get(
                k,
                expected.strftime("%Y%m%d")
                if dtype == pl.Date
                else f"value-{len(calls)}"
                if dtype == pl.String
                else 1,
            )
            for k, dtype in spec.columns.items()
        }
        if spec.period_field:
            row[spec.period_field] = period_token(spec.mode, expected)
        if "trade_time" in row:
            row["trade_time"] = f"{expected} 09:35:00"
        return [row]

    _mock(monkeypatch, answer)
    table = f"ts_{api}"
    result = get_step(table).fn(lake, DAY, "declared", {})
    n = (2 if spec.mode == "index" or spec.scope == "index" else 1) * len(spec.params)
    assert len(calls) == n and result["rows_written"] == n
    frame = pl.read_parquet(next(lake.staging_root.rglob("*.parquet")))
    assert frame.schema == DATASET_SCHEMAS[table]
    assert frame.n_unique(subset=PRIMARY_KEYS[table]) == n
    assert frame["source"].to_list() == ["tushare"] * n
    assert frame[spec.date_col].to_list() == [expected] * n


@pytest.mark.parametrize(
    "field,value",
    [
        ("trade_date", "20240724"),
        ("ts_code", None),
        ("adj_factor", "nan"),
        ("adj_factor", -1),
        ("adj_factor", None),
    ],
)
def test_invalid_row_does_not_publish(lake, monkeypatch, field, value):
    row = {"trade_date": "20240725", "ts_code": "510050.SH", "adj_factor": 1}
    row[field] = value
    _mock(monkeypatch, lambda api, p: [row])
    with pytest.raises(SourcePayloadError):
        get_step("ts_fund_adj").fn(lake, DAY, "invalid", {})
    assert not list(lake.staging_root.rglob("*.parquet"))


def test_pages_with_conflicting_keys_rejected(lake, monkeypatch):
    def answer(api, p):
        row = {"trade_date": "20240725", "ts_code": "510050.SH", "adj_factor": 1}
        if p["offset"] == 0:
            return [row, dict(row, ts_code="510300.SH")]
        return [dict(row, adj_factor=2)]

    _mock(monkeypatch, answer)
    with pytest.raises(SourcePayloadError, match="duplicate key"):
        get_step("ts_fund_adj").fn(lake, DAY, "overlap", {})
    assert not list(lake.staging_root.rglob("*.parquet"))


def test_absent_second_scope_does_not_settle_an_index_day(lake, monkeypatch):
    def answer(api, p):
        if p["ts_code"] == "399006.SZ":
            return []
        return [{"trade_date": "20240725", "ts_code": "000300.SH", "close": 123.4}]

    _mock(monkeypatch, answer)
    with pytest.raises(SourceUnavailableError):
        get_step("ts_index_daily").fn(lake, DAY, "partial", {})
    assert not list(lake.staging_root.rglob("*.parquet"))


def test_snapshots_cannot_be_backdated(lake):
    set_backfill(lake, active=True, start=DAY, end=DAY, redo="all")
    with pytest.raises(ValueError, match="backdated"):
        get_step("ts_etf_basic").fn(lake, DAY, "backdate", {})


def test_sparse_empty_but_missing_prices_fail(lake, monkeypatch):
    _mock(monkeypatch, lambda api, p: [])
    assert get_step("ts_suspend_d").fn(lake, DAY, "sparse", {})["rows_written"] == 0
    with pytest.raises(SourceUnavailableError):
        get_step("ts_fund_adj").fn(lake, DAY, "dense", {})


def test_two_day_backfill_uses_same_parser_and_stages_each_partition(lake, monkeypatch):
    set_backfill(lake, active=True, start=date(2024, 7, 24), end=DAY, redo="all")
    _mock(
        monkeypatch,
        lambda api, p: [{"trade_date": p["trade_date"], "ts_code": "510050.SH", "adj_factor": 1.2}],
    )
    out = get_step("ts_fund_adj").fn(lake, DAY, "backfill", {})
    assert out["days_fetched"] == 2 and out["rows_written"] == 2
    assert len(list(lake.staging_root.rglob("*.parquet"))) == 2


def test_catalog_when_only_trade_calendar_has_data(lake, monkeypatch):
    from tests.catalog_seed import publish_rows

    from cnequity.query.reader import list_datasets

    _mock(
        monkeypatch,
        lambda api, p: [
            dict(exchange=p["exchange"], cal_date="20240725", pretrade_date="20240724", is_open=1)
        ],
    )
    get_step("ts_trade_cal").fn(lake, DAY, "calendar", {})
    rows = pl.read_parquet(list(lake.staging_root.rglob("*.parquet")))
    assert publish_rows(lake, "ts_trade_cal", rows) is not None
    inventory = list_datasets(config=lake).filter(pl.col("dataset") == "ts_trade_cal")
    assert inventory["coverage_start"].item() == inventory["coverage_end"].item() == DAY
