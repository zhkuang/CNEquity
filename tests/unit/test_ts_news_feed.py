"""Offline fixtures for Tushare fast news. Only timestamps and response shapes are real."""

from datetime import date, datetime, timezone

import polars as pl
import pytest

from cnequity.datasets.tushare.news_feed import parse
from cnequity.domain.tushare_information import ROW_SCHEMAS

DAY = date(2024, 7, 25)
FIELDS = ["datetime", "title", "content"]
ROW = ["2024-07-25 00:01:02", None, "First line.\nSecond line."]


def test_original_text_and_local_date_survive_utc_conversion():
    frame = parse("news", FIELDS[::-1], [ROW[::-1]], DAY, src="sina")
    assert frame.schema == ROW_SCHEMAS["news"]
    assert frame.row(0, named=True) == {
        "event_id": frame["event_id"].item(),
        "event_date": DAY,
        "published_at": datetime(2024, 7, 24, 16, 1, 2, tzinfo=timezone.utc),
        "src": "sina",
        "title": None,
        "content": ROW[2],
        "source": "tushare",
    }


def test_midnight_is_not_a_placeholder_on_a_seconds_feed():
    rows = [
        ["2024-07-25 00:00:00", "Title", "Body"],
        ["2024-07-24T16:00:00+00:00", "Title", "Body"],
    ]
    frame = parse("news", FIELDS, rows, DAY, src="cls")
    assert frame["published_at"].item() == datetime(2024, 7, 24, 16, tzinfo=timezone.utc)


def test_distinct_flashes_and_publishers_round_trip_with_stable_ids():
    other = [ROW[0], "Another title", "Another story."]
    rows = [ROW, [ROW[0], "  ", ROW[2]], other, [ROW[0], None, "Separate story."]]
    frame = parse("news", FIELDS, rows, DAY, src="sina")
    assert frame.height == frame["event_id"].n_unique() == 3
    assert frame["title"].to_list() == [None, "Another title", None]
    keys = set(frame["event_id"])
    assert all(keys)
    assert keys == set(parse("news", FIELDS, rows[::-1], DAY, src="sina")["event_id"])
    assert keys.isdisjoint(parse("news", FIELDS, rows, DAY, src="cls")["event_id"])


def test_empty_response_is_typed_without_inventing_a_record():
    expected = pl.DataFrame(schema=ROW_SCHEMAS["news"])
    assert parse("news", [], [], DAY, src="cls").equals(expected)
    assert parse("news", FIELDS, [], DAY, src="cls").equals(expected)


@pytest.mark.parametrize(
    "bad",
    [
        ["2024-07-24 23:59:59", None, "previous day"],
        ["2024-07-26 00:00:01", None, "next day"],
        ["2024-07-25", None, "no clock"],
        ["18:01:02", None, "no date"],
        ["2024-07-25T16:00:01+00:00", None, "wrong Shanghai date"],
        ["2024-07-25 25:01:00", None, "invalid clock"],
        [None, None, "no time"],
        [ROW[0], "Headline", None],
        [ROW[0], "Headline", "   "],
        [ROW[0], None, 1],
        [ROW[0], 123, "invalid title"],
        ROW[:-1],
    ],
)
def test_unusable_item_blocks_the_whole_result(bad):
    with pytest.raises(ValueError):
        parse("news", FIELDS, [ROW, bad], DAY, src="cls")


def test_invalid_request_or_field_set_is_rejected():
    with pytest.raises(ValueError, match="publisher"):
        parse("news", FIELDS, [ROW], DAY)
    with pytest.raises(ValueError, match="fields"):
        parse("news", ["datetime", "content", "content"], [ROW], DAY, src="cls")
    with pytest.raises(ValueError, match="API"):
        parse("major_news", FIELDS, [ROW], DAY, src="cls")
