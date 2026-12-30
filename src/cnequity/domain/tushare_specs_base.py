"""Vendor contracts for optional Tushare tables, independent of runtime config."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

import polars as pl


@dataclass(frozen=True)
class Spec:
    title: str
    columns: dict[str, pl.DataType | type[pl.DataType]]
    key: tuple[str, ...]
    units: dict[str, str] = field(default_factory=dict)
    mode: Literal[
        "day", "snapshot", "index", "window", "month", "quarter", "week", "year", "minute"
    ] = "day"
    date_col: str = "trade_date"
    nonnegative: tuple[str, ...] = ()
    positive: tuple[str, ...] = ()
    sparse: bool = False
    page_size: int = 2000
    tier: str = "L1"
    params: tuple[dict[str, str], ...] = field(default_factory=lambda: ({},))
    calendar: bool = False
    scope: str = ""
    code_param: str = "ts_code"
    date_param: str = ""
    period_field: str = ""
    row_id: bool = False
    passthrough: bool = False
    inject: tuple[str, ...] = ()
    realtime: bool = False

    @property
    def periodic(self) -> bool:
        return self.mode in ("month", "quarter", "year", "week")

    @property
    def fields(self) -> str:
        return "" if self.passthrough else ",".join(k for k in self.columns if k not in self.inject)

    def __post_init__(self):
        if not self.key or self.date_col not in self.key or len(set(self.key)) != len(self.key):
            raise ValueError(f"{self.title}: missing partition or duplicate key")
        if self.mode == "snapshot":
            if self.date_col != "as_of_date" or self.date_col in self.columns:
                raise ValueError("snapshot dates are assigned locally")
        elif self.period_field:
            if (
                not self.periodic
                or self.period_field not in self.columns
                or self.date_col in self.columns
            ):
                raise ValueError(f"{self.title}: invalid period field")
        elif self.mode == "minute":
            if not self.scope or "trade_time" not in self.columns or self.date_col in self.columns:
                raise ValueError(f"{self.title}: invalid minute contract")
        elif self.columns.get(self.date_col) != pl.Date:
            raise ValueError(f"{self.title}: missing date column")
        if self.realtime and (self.mode != "snapshot" or not self.scope):
            raise ValueError("live quotes require a scoped snapshot")
        if self.row_id != ("row_id" in self.key) or not set(self.inject) <= set(self.columns):
            raise ValueError(f"{self.title}: invalid generated field")
        if not self.params or not 1 <= self.page_size <= 3000:
            raise ValueError(f"{self.title}: invalid pages or scopes")
        if set(self.columns) & {"source", "data_version", "fetched_at", "row_id", "extra_json"}:
            raise ValueError("reserved storage column")
        if not set((*self.key, *self.nonnegative, *self.positive, *self.units)) <= set(
            self.columns
        ) | {self.date_col, "row_id"}:
            raise ValueError(f"{self.title}: undeclared field")

    @property
    def schema(self):
        return {
            **self.columns,
            self.date_col: pl.Date,
            **({"row_id": pl.String} if self.row_id else {}),
            **({"extra_json": pl.String} if self.passthrough else {}),
            "source": pl.String,
            "data_version": pl.String,
            "fetched_at": pl.Datetime("us", "UTC"),
        }
