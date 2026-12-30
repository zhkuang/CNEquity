"""Offline tests of Tushare policy metadata and optional full text."""

from datetime import date, datetime, timezone

import pytest

from cnequity.datasets.tushare.policy_feed import parse
from cnequity.domain.tushare_information import ROW_SCHEMAS

DAY = date(2026, 12, 22)
FIELDS = ["pubtime", "title", "pcode", "puborg", "ptype"]
ROW = ["2026-12-22 00:10:00", "关于测试文件的通知", "测试〔2026〕1号", "示例部门", "科技"]


def test_default_fields_preserve_local_day_and_document_identity():
    frame = parse("npr", FIELDS[::-1], [ROW[::-1], ROW[::-1]], DAY)
    assert frame.schema == ROW_SCHEMAS["npr"]
    assert frame.height == 1
    row = frame.row(0, named=True)
    assert row["event_date"] == DAY
    assert row["published_at"] == datetime(2026, 12, 21, 16, 10, tzinfo=timezone.utc)
    assert row["source"] == "tushare"
    assert row["url"] is row["content_html"] is None
    for key, value in zip(FIELDS[1:], ROW[1:], strict=True):
        assert row[key] == value

    html = "  <p>中文正文</p>\n"
    full = parse(
        "npr", FIELDS + ["url", "content_html"], [[*ROW, "https://example.org/a", html]], DAY
    ).row(0, named=True)
    assert full["event_id"] == row["event_id"]
    assert full["content_html"] == html
    assert full["url"] == "https://example.org/a"


def test_same_title_and_time_may_refer_to_different_document_numbers():
    row = [*ROW[:2], None, *ROW[3:]]
    result = parse("npr", FIELDS, [row, ROW], DAY)
    assert result["event_id"].n_unique() == 2
    assert result["pcode"].to_list() == [None, ROW[2]]


def test_date_only_is_not_midnight_and_blank_enrichment_is_unknown():
    row = [DAY.isoformat(), *ROW[1:], " ", None]
    result = parse("npr", FIELDS + ["url", "content_html"], [row], DAY).row(0, named=True)
    assert result["published_at"] is result["url"] is result["content_html"] is None
    assert parse("npr", [], [], DAY).schema == ROW_SCHEMAS["npr"]


@pytest.mark.parametrize(
    "bad",
    [
        [None, *ROW[1:]],
        ["10:00:00", *ROW[1:]],
        ["2026-12-21", *ROW[1:]],
        ["2026-12-23 00:01:00", *ROW[1:]],
        [ROW[0], " ", *ROW[2:]],
        [*ROW[:-1], 7],
        ROW[:-1],
    ],
)
def test_bad_row_rejects_the_entire_response(bad):
    with pytest.raises(ValueError):
        parse("npr", FIELDS, [ROW, bad], DAY)


def test_ambiguous_columns_and_conflicting_duplicates_are_rejected():
    with pytest.raises(ValueError, match="fields"):
        parse("npr", [*FIELDS, "title"], [[*ROW, "标题"]], DAY)
    with pytest.raises(ValueError, match="conflicting"):
        parse("npr", FIELDS + ["content_html"], [[*ROW, "一"], [*ROW, "二"]], DAY)
