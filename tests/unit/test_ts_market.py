"""Boundaries not covered by the all-table registry smoke test."""

import json
from datetime import date

import duckdb
import httpx
import pytest

from cnequity.config import Config
from cnequity.datasets.tushare.declared import parse
from cnequity.datasets.tushare.scopes import previous_close, requests_for
from cnequity.domain.tushare_specs import SPECS
from cnequity.orchestrator.registry import get_step
from cnequity.query.views import _empty_view_sql
from cnequity.run_scope import set_backfill

DAY = date(2024, 6, 30)


def test_minute_frequency_keys_and_time_range():
    spec = SPECS["stk_mins"]
    params = requests_for(spec, DAY, [], {"stock": ["000001.SZ"]}, "15min")[0]
    assert params == {
        "ts_code": "000001.SZ",
        "freq": "15min",
        "start_date": "2024-06-30 00:00:00",
        "end_date": "2024-06-30 23:59:59",
    }
    cols = spec.fields.split(",")
    row = ["000001.SZ", "2024-06-30 10:30:00", 1, 1, 1, 1, 1, 1]
    frame = parse("stk_mins", cols, [row], DAY, params)
    assert frame["freq"][0] == "15min" and frame["trade_date"][0] == DAY
    assert "freq" in spec.key
    with pytest.raises(ValueError, match="trade_time"):
        parse("stk_mins", cols, [row], date(2024, 6, 29), params)
    with pytest.raises(ValueError, match="requested ts_code"):
        parse("stk_mins", cols, [row], DAY, {**params, "ts_code": "600519.SH"})
    with pytest.raises(ValueError, match="minute_frequency"):
        requests_for(spec, DAY, [], {"stock": ["000001.SZ"]}, "1h")


def test_live_never_asks_for_backdated_ticks(tmp_path):
    spec = SPECS["rt_etf_min"]
    p = requests_for(spec, DAY, [], {"etf": ["510300.SH"]}, "1min")[0]
    assert p == {"ts_code": "510300.SH", "freq": "1MIN"}
    with pytest.raises(ValueError, match="trade_time"):
        parse(
            "rt_etf_min",
            ["trade_time", "freq", "ts_code", "close"],
            [["2024-06-28 15:00:00", "1min", "510300.SH", 2.5]],
            DAY,
            p,
        )
    actual = parse(
        "rt_etf_min",
        ["trade_time", "freq", "ts_code", "close", "other"],
        [["2024-06-30 15:00:00", "1min", "510300.SH", 2.5, 7]],
        DAY,
        p,
    )
    assert actual["as_of_date"][0] == DAY and actual["trade_time"][0].startswith("2024-06-30")
    assert json.loads(actual["extra_json"][0]) == {"other": 7}
    lake = Config(data_root=tmp_path, sources={"tushare": True}, tushare_token="offline-test")
    set_backfill(lake, active=True, start=DAY, end=DAY, redo="all")
    with pytest.raises(ValueError, match="cannot be backdated"):
        get_step("ts_rt_etf_min").fn(lake, DAY, "no-network", {})


@pytest.mark.parametrize(
    ("mode", "day", "end"),
    [
        ("week", "2024-01-01", "2023-12-31"),
        ("month", "2024-03-01", "2024-02-29"),
        ("quarter", "2024-01-31", "2023-12-31"),
        ("year", "2024-10-01", "2023-12-31"),
    ],
)
def test_closed_observation_periods(mode, day, end):
    assert previous_close(mode, date.fromisoformat(day)) == date.fromisoformat(end)


@pytest.mark.parametrize("redo", ["all", "gaps"])
def test_backfill_requests_only_period_ends(tmp_path, monkeypatch, redo):
    cfg = Config(
        data_root=tmp_path,
        sources={"tushare": True},
        source_intervals={"tushare": 0},
        tushare_token="offline-test",
    )
    cfg.staging_root.mkdir(parents=True)
    set_backfill(cfg, active=True, start=date(2024, 1, 1), end=DAY, redo=redo)
    calls = []

    def post(self, url, *, json):
        q = json["params"]["q"]
        calls.append(q)
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"code": 0, "data": {"fields": ["quarter", "gdp"], "items": [[q, 5.0]]}},
        )

    monkeypatch.setattr(httpx.Client, "post", post)
    result = get_step("ts_cn_gdp").fn(cfg, DAY, "two-quarters", {})
    assert result["rows_written"] == 2 and calls == ["2024Q1", "2024Q2"]


def test_numeric_rate_tenors_in_duckdb():
    with duckdb.connect(":memory:") as con:
        con.execute(_empty_view_sql("ts_shibor"))
        assert con.execute('SELECT "on","1w","3m" FROM ts_shibor').fetchall() == []
