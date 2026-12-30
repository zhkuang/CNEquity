"""Exercise the optional event group through the native registry, without a network."""

from datetime import date

import httpx
import polars as pl
import pytest

from cnequity.config import Config
from cnequity.domain.datasets import get_dataset
from cnequity.orchestrator.outcomes import SourcePayloadError, SourceUnavailableError
from cnequity.orchestrator.registry import get_step
from cnequity.quality.planned_coverage import coverage_of
from cnequity.run_scope import set_backfill
from cnequity.steps.tushare_information import INFORMATION_TABLES
from cnequity.storage.raw_archive import RawPayloadArchive

DAY = date(2024, 7, 27)  # Saturday
NEWS = ["datetime", "title", "content"]


@pytest.fixture
def cfg(tmp_path):
    config = Config(
        data_root=tmp_path,
        sources={"tushare": True},
        tushare_token="offline-fixture",
        source_intervals={"tushare": 0},
        raw_archive_datasets=[f"ts_{api}" for api in INFORMATION_TABLES],
        tushare_session_page_size=3,
    )
    config.staging_root.mkdir(parents=True)
    return config


def _run(cfg, monkeypatch, api, answer):
    def post(self, url, *, json):
        assert json["api_name"] == api
        fields, rows = answer(json["params"])
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"code": 0, "data": {"fields": fields, "items": rows}},
        )

    monkeypatch.setattr(httpx.Client, "post", post)
    return get_step("ts_" + api).fn(cfg, DAY, "info-run", {})


def _staged(cfg):
    return list(cfg.staging_root.rglob("*.parquet"))


def test_calendar_registry_and_no_key(cfg, monkeypatch):
    cfg.tushare_token = None
    for api in INFORMATION_TABLES:
        coverage = coverage_of(get_dataset(f"ts_{api}"), DAY)
        assert (coverage.grain, coverage.column) == ("day", "event_date")
        assert _run(cfg, monkeypatch, api, lambda p: pytest.fail("HTTP"))["status"] == "skipped"


def test_capped_news_splits_at_second_boundary_and_replays_all_receipts(cfg, monkeypatch):
    boundary = "2024-07-27 11:59:59"
    rows = [["2024-07-27 " + t, None, t] for t in ("00:00:00", "11:59:59", "23:59:59")]

    def answer(p):
        assert p["src"] == "cls" and p["limit"] == 3 and "offset" not in p
        if p["end_date"] == boundary:
            return NEWS, rows[:2]
        if p["start_date"] == boundary:
            return NEWS, rows[1:]
        return NEWS, rows

    assert _run(cfg, monkeypatch, "news", answer)["rows_written"] == 3
    frame = pl.read_parquet(_staged(cfg)[0])
    assert frame["event_id"].n_unique() == 3
    assert frame["event_date"].unique().item() == DAY
    records = list(RawPayloadArchive(cfg.meta_root).records("ts_news"))
    assert len(records) == 3
    assert all("token" not in r.request_params for r in records)


def test_news_must_not_settle_a_partial_publisher_set(cfg, monkeypatch):
    cfg.tushare_news_sources = ["cls", "sina"]

    def answer(p):
        return NEWS, ([["2024-07-27 03:00:00", None, "flash"]] if p["src"] == "cls" else [])

    with pytest.raises(SourceUnavailableError):
        _run(cfg, monkeypatch, "news", answer)
    assert not _staged(cfg)


def test_provider_ignoring_a_smaller_news_window_is_rejected(cfg, monkeypatch):
    rows = [["2024-07-27 17:00:00", None, str(i)] for i in range(3)]
    with pytest.raises(SourcePayloadError, match="outside"):
        _run(cfg, monkeypatch, "news", lambda p: (NEWS, rows))
    assert not _staged(cfg)


def test_policy_text_is_explicit_and_its_request_is_archived(cfg, monkeypatch):
    cfg.tushare_policy_full_text = True
    fields = ["pubtime", "title", "pcode", "puborg", "ptype", "url", "content_html"]
    row = ["2024-07-27 00:01:00", "Notice", None, "Agency", None, None, "<p>text</p>"]
    _run(cfg, monkeypatch, "npr", lambda p: (fields, [row]))
    (record,) = RawPayloadArchive(cfg.meta_root).records("ts_npr")
    assert record.request_params["fields"] == ",".join(fields)
    frame = pl.read_parquet(_staged(cfg)[0])
    assert frame["content_html"].item() == row[-1]
    assert frame["published_at"].item().isoformat() == "2024-07-26T16:01:00+00:00"


def test_policy_walks_calendar_weekend_and_keeps_empty_response_unsettled(cfg, monkeypatch):
    seen = []
    set_backfill(cfg, active=True, start=date(2024, 7, 26), end=DAY, redo="all")

    def answer(p):
        day = p["start_date"][:10]
        seen.append(day)
        assert p["end_date"] == day + " 23:59:59"
        return ["pubtime", "title", "pcode", "puborg", "ptype"], (
            [[day + " 12:00:00", "Notice", None, "Agency", None]] if day.endswith("27") else []
        )

    result = _run(cfg, monkeypatch, "npr", answer)
    assert seen == ["2024-07-26", "2024-07-27"]
    assert result["days_fetched"] == 1 and result["failed_days"] == 1
    assert result["coverage_status"] == "partial"
    assert pl.read_parquet(_staged(cfg)[0])["event_date"].item() == DAY


@pytest.mark.parametrize("api", ["anns_d", "idx_anns"])
def test_announcements_use_calendar_date_and_publish_only_after_tail(cfg, monkeypatch, api):
    offsets = []

    def answer(p):
        assert p["ann_date"] == "20240727"
        offsets.append(p["offset"])
        names = (
            ["ann_date", "ts_code", "title", "url"]
            if api == "anns_d"
            else ["ann_date", "source", "title", "url", "type"]
        )
        extra = [] if api == "anns_d" else ["change"]
        return names, [
            [p["ann_date"], "511650.SH", "notice", f"https://example.org/{i}", *extra]
            for i in range(p["offset"], min(p["offset"] + 3, 4))
        ]

    assert _run(cfg, monkeypatch, api, answer)["rows_written"] == 4
    assert offsets == [0, 3]
    assert pl.read_parquet(_staged(cfg)[0])["published_at"].null_count() == 4
