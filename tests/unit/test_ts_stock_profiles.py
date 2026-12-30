"""Daily provider observations stay separate from native trading status inference."""

import json
from datetime import date

import pytest

from cnequity.datasets.tushare.declared import parse
from cnequity.datasets.tushare.scopes import requests_for
from cnequity.domain.tushare_specs import SPECS

DAY = date(2026, 9, 30)


def test_stock_st_preserves_warning_types_and_never_invents_normal_rows():
    spec = SPECS["stock_st"]
    assert spec.sparse and spec.page_size <= 1000
    assert requests_for(spec, DAY, []) == [{"trade_date": "20260930"}]
    fields = ["ts_code", "name", "trade_date", "type", "type_name"]
    assert spec.fields == ",".join(fields)
    assert parse("stock_st", fields, [], DAY, {}).is_empty()
    identity = ["000010.SZ", "*ST示例", "20260930"]
    rows = [[*identity, "ST", "风险警示板"], [*identity, "OTHER", "另一类别"]]
    frame = parse("stock_st", fields, rows, DAY, {})
    assert frame.n_unique(subset=list(spec.key)) == 2
    assert frame["type"].to_list() == ["ST", "OTHER"]
    with pytest.raises(ValueError, match="missing primary key"):
        parse("stock_st", fields, [[*identity, None, "风险警示板"]], DAY, {})


def test_historical_profiles_keep_reported_values_and_additional_columns():
    spec = SPECS["bak_basic"]
    assert spec.fields == "" and not spec.sparse
    assert requests_for(spec, DAY, []) == [{"trade_date": "20260930"}]
    fields = ["ts_code", "trade_date", "name", "list_date", "pe", "holder_num", "new_metric"]
    rows = [["000001.SZ", "20260930", "示例银行", "19910403", -2.5, "58", 19.4]]
    frame = parse("bak_basic", fields, rows, DAY, {})
    assert frame["list_date"].item() == date(1991, 4, 3)
    assert frame["pe"].item() == -2.5
    assert frame["holder_num"].item() == 58
    assert frame["eps"].item() is None
    assert json.loads(frame["extra_json"].item()) == {"new_metric": 19.4}
    rows[0][1] = "20260929"
    with pytest.raises(ValueError, match="wrong trade_date"):
        parse("bak_basic", fields, rows, DAY, {})
