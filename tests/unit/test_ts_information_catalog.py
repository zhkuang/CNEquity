"""Offline catalog parsing and native event steps for the three metadata feeds."""

from datetime import date

import httpx
import polars as pl
import pytest

from cnequity.config import Config
from cnequity.datasets.tushare.information_catalog import FIELDS, parse
from cnequity.orchestrator.outcomes import SourcePayloadError, SourceUnavailableError
from cnequity.orchestrator.registry import get_step
from cnequity.run_scope import set_backfill
from cnequity.storage.raw_archive import RawPayloadArchive

DAY = date(2024, 7, 27)  # Saturday
REPORT = ["20240727", "央行报告", "https://example.org/a", "https://example.org/a.pdf"]


@pytest.fixture
def cfg(tmp_path):
    config = Config(
        data_root=tmp_path,
        sources={"tushare": True},
        tushare_token="offline-fixture",
        source_intervals={"tushare": 0},
        raw_archive_datasets=[f"ts_{api}" for api in FIELDS],
        tushare_session_page_size=3,
    )
    config.staging_root.mkdir(parents=True)
    return config


def _run(cfg, monkeypatch, api, answer):
    def post(self, url, *, json):
        assert json["api_name"] == api
        assert json["fields"] == ("" if api == "major_news" else ",".join(FIELDS[api]))
        names, rows = answer(json["params"])
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"code": 0, "data": {"fields": names, "items": rows}},
        )

    monkeypatch.setattr(httpx.Client, "post", post)
    return get_step(f"ts_{api}").fn(cfg, DAY, "catalog-run", {})


def _frame(cfg):
    (path,) = cfg.staging_root.rglob("*.parquet")
    return pl.read_parquet(path)


@pytest.mark.parametrize(
    "api,expected,row",
    [
        ("cctv_news", {"date": "20240727"}, ["20240727", "新闻标题"]),
        ("monetary_policy", {"start_date": "20240727", "end_date": "20240727"}, REPORT),
    ],
)
def test_date_only_catalog_uses_calendar_day_and_no_artificial_timestamp(
    cfg, monkeypatch, api, expected, row
):
    def answer(params):
        assert params == expected
        return list(FIELDS[api]), [row, row]

    assert _run(cfg, monkeypatch, api, answer)["rows_written"] == 1
    frame = _frame(cfg)
    assert frame["event_date"].item() == DAY
    assert frame["published_at"].item() is None
    assert frame["title"].item() == row[1]
    if api == "monetary_policy":
        assert frame["pdf_url"].item() == REPORT[-1]
    (record,) = RawPayloadArchive(cfg.meta_root).records(f"ts_{api}")
    assert record.request_params["fields"] == ",".join(FIELDS[api])


def test_major_news_splits_by_time_and_preserves_named_publishers(cfg, monkeypatch):
    cfg.tushare_major_news_sources = ["财联社", "新华网", "财联社"]
    calls = []

    def answer(params):
        publisher = params["src"]
        calls.append(publisher)
        assert publisher in {"财联社", "新华网"} and params["limit"] == 3
        stamps = ["2024-07-27 " + t for t in ("02:00:00", "11:59:59", "23:59:59")]
        return ["title", "pub_time", "src"], [
            ["新闻", t, publisher]
            for t in stamps
            if params["start_date"] <= t <= params["end_date"]
        ]

    assert _run(cfg, monkeypatch, "major_news", answer)["rows_written"] == 6
    frame = _frame(cfg)
    assert calls == ["财联社"] * 3 + ["新华网"] * 3
    assert frame["event_id"].n_unique() == 6
    assert frame["published_at"].min().isoformat() == "2024-07-26T18:00:00+00:00"


def test_mixed_wire_uses_actual_publishers_and_splits_before_filtering(cfg, monkeypatch):
    cfg.tushare_major_news_sources = ["财联社"]
    calls = []

    def answer(params):
        calls.append(params)
        wire = [
            ["2024-07-27 03:00:00", "其他来源", "新华网"],
            ["2024-07-27 07:00:00", "早报", "财联社"],
            ["2024-07-27 13:00:00", "午报", "财联社"],
            ["2024-07-27 18:00:00", "晚报", "财联社"],
        ]
        return list(FIELDS["major_news"]), [
            row for row in wire if params["start_date"] <= row[0] <= params["end_date"]
        ][: params["limit"]]

    assert _run(cfg, monkeypatch, "major_news", answer)["rows_written"] == 3
    assert len(calls) == 3
    assert set(_frame(cfg)["title"]) == {"早报", "午报", "晚报"}
    assert set(_frame(cfg)["src"]) == {"财联社"}


def test_major_news_backfill_cannot_assume_prior_publisher_coverage(cfg, monkeypatch):
    set_backfill(cfg, active=True, start=DAY, end=DAY)
    monkeypatch.setattr("cnequity.quality.planned_coverage.settled_days", lambda *a, **k: {DAY})
    cfg.tushare_major_news_sources = ["新华网"]

    def answer(params):
        assert params["src"] == "新华网"
        return ["title", "pub_time", "src"], [["标题", "2024-07-27 08:00:00", "新华网"]]

    result = _run(cfg, monkeypatch, "major_news", answer)
    assert result["days_fetched"] == 1
    assert _frame(cfg)["src"].item() == "新华网"


def test_monetary_backfill_accepts_confirmed_empty_days(cfg, monkeypatch):
    set_backfill(cfg, active=True, start=date(2024, 7, 26), end=DAY, redo="all")

    def answer(params):
        assert params["start_date"] == params["end_date"]
        rows = [REPORT] if params["start_date"] == "20240727" else []
        return list(FIELDS["monetary_policy"]), rows

    result = _run(cfg, monkeypatch, "monetary_policy", answer)
    assert result["days_confirmed_empty"] == 1 and result["failed_days"] == 0
    assert _frame(cfg)["title"].item() == REPORT[1]


def test_empty_monetary_day_requires_real_columns(cfg, monkeypatch):
    api = "monetary_policy"
    with pytest.raises(SourcePayloadError, match="fields"):
        _run(cfg, monkeypatch, api, lambda p: ([], []))
    assert _run(cfg, monkeypatch, api, lambda p: (list(FIELDS[api]), []))["rows_written"] == 0
    assert not list(cfg.staging_root.rglob("*.parquet"))


def test_empty_broadcast_is_not_a_complete_catalog(cfg, monkeypatch):
    with pytest.raises(SourceUnavailableError):
        _run(cfg, monkeypatch, "cctv_news", lambda p: (["date", "title"], []))


@pytest.mark.parametrize(
    "api,row",
    [
        ("cctv_news", ["20240726", "wrong date"]),
        ("cctv_news", ["20240727", " "]),
        ("major_news", ["2024-07-27 20:56:47", "story", "新华网"]),
        ("major_news", ["2024-07-27", "story", "财联社"]),
        ("major_news", ["13:00:00", "story", "财联社"]),
        ("monetary_policy", [*REPORT[:-1], "file:///private.pdf"]),
    ],
)
def test_catalog_rejects_invalid_data(api, row):
    with pytest.raises(ValueError):
        parse(api, list(FIELDS[api]), [row], DAY, src="财联社")


def test_same_release_with_conflicting_links_is_not_silently_overwritten():
    changed = [*REPORT[:-1], "https://example.org/correction.pdf"]
    with pytest.raises(ValueError, match="conflicting"):
        parse("monetary_policy", list(FIELDS["monetary_policy"]), [REPORT, changed], DAY)
