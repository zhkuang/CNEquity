"""Offline contracts for issuer and index announcements."""

from datetime import date, datetime, timezone

import polars as pl
import pytest

from cnequity.datasets.tushare.disclosures import parse
from cnequity.domain.tushare_information import ROW_SCHEMAS

_DAY = date(2024, 7, 25)
_ISSUER = ["ann_date", "ts_code", "name", "title", "url"]
_ROW = ["20240725", "511650.SH", "Fund", "Notice", "http://example.org/a.pdf"]
_INDEX = ["ann_date", "title", "url", "source", "type"]


def test_preserves_securities_and_links_even_when_titles_repeat():
    bond = [_ROW[0], "113519.SH", "Bond", *_ROW[3:]]
    other = [*_ROW[:-1], "https://example.org/item?id=2"]
    special = [_ROW[0], "C1523.SZ", None, *_ROW[3:]]
    rows = [_ROW, bond, other, special, _ROW]
    frame = parse("anns_d", _ISSUER, rows, _DAY)
    assert frame["event_id"].n_unique() == frame.height == 4
    assert frame["ts_code"].to_list() == ["511650.SH", "113519.SH", "511650.SH", "C1523.SZ"]
    assert frame["published_at"].null_count() == 4
    assert frame["source"].to_list() == ["tushare"] * 4
    reordered = parse("anns_d", _ISSUER[::-1], [r[::-1] for r in rows], _DAY)
    assert reordered.equals(frame)


@pytest.mark.parametrize("field", ["rec_time", "ann_time"])
@pytest.mark.parametrize("value", [None, "", "00:00:00", "2024-07-25 00:00:00"])
def test_missing_or_placeholder_time_never_implies_intraday_availability(field, value):
    frame = parse("anns_d", [*_ISSUER, field], [[*_ROW, value]], _DAY)
    assert frame["event_date"].item() == _DAY
    assert frame["published_at"].item() is None


def test_gateway_aliases_and_prior_evening_are_kept_without_shifting_the_event_date():
    names = [*_ISSUER, "symbol", "ann_type", "ann_time"]
    item = [*_ROW, "511650", "fund", "2024-07-24 19:30:00"]
    frame = parse("anns_d", names, [item], _DAY)
    assert frame["published_at"].item() == datetime(2024, 7, 24, 11, 30, tzinfo=timezone.utc)
    assert frame["event_date"].item() == _DAY
    assert frame["event_id"].item() == parse("anns_d", _ISSUER, [_ROW], _DAY)["event_id"].item()
    with pytest.raises(ValueError, match="conflicting"):
        parse("anns_d", [*names, "rec_time"], [[*item, "2024-07-25 10:15:00"]], _DAY)


def test_index_source_is_the_publisher_and_missing_links_have_stable_keys():
    row = ["20240725", "Revision", None, "A", "Rule"]
    second = [*row[:3], "B", "Rule"]
    frame = parse("idx_anns", _INDEX, [row, second, row], _DAY)
    assert frame["event_id"].n_unique() == frame.height == 2
    assert frame["publisher"].to_list() == ["A", "B"]
    assert frame["source"].to_list() == ["tushare", "tushare"]
    assert frame["published_at"].null_count() == 2
    no_url = parse(
        "idx_anns",
        ["ann_date", "source", "type", "title"],
        [["20240725", "A", "Rule", "Revision"]],
        _DAY,
    )
    assert no_url["event_id"].item() == frame["event_id"][0]


@pytest.mark.parametrize("api", ["anns_d", "idx_anns"])
def test_empty_is_typed(api):
    frame = parse(api, [], [], _DAY)
    assert frame.is_empty() and frame.schema == ROW_SCHEMAS[api]
    assert frame.schema["event_date"] == pl.Date


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("ts_code", None),
        ("title", " "),
        ("ann_date", "20240726"),
        ("name", 3),
        ("url", None),
        ("url", "javascript:void(0)"),
        ("url", "https://"),
    ],
)
def test_rejects_invalid_issuer_row(field, value):
    row = _ROW.copy()
    row[_ISSUER.index(field)] = value
    with pytest.raises(ValueError):
        parse("anns_d", _ISSUER, [row], _DAY)


def test_bad_shapes_or_conflicting_rows_fail_closed():
    with pytest.raises(ValueError, match="fields"):
        parse("anns_d", [*_ISSUER, "title"], [[*_ROW, "Notice"]], _DAY)
    with pytest.raises(ValueError, match="malformed"):
        parse("anns_d", _ISSUER, [_ROW[:-1]], _DAY)
    with pytest.raises(ValueError, match="conflicting"):
        parse("anns_d", _ISSUER, [_ROW, [*_ROW[:3], "Different", _ROW[-1]]], _DAY)
