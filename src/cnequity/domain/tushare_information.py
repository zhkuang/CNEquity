"""Event dates are Shanghai calendar dates. Publication times, when known, are UTC."""

import polars as pl

_TEXT = {
    "news": ("src", "title", "content"),
    "major_news": ("src", "title"),
    "cctv_news": ("title",),
    "monetary_policy": ("title", "url", "pdf_url"),
    "anns_d": ("ts_code", "name", "title", "url"),
    "idx_anns": ("publisher", "type", "title", "url"),
    "npr": ("title", "pcode", "puborg", "ptype", "url", "content_html"),
}
ROW_SCHEMAS = {
    api: {
        "event_id": pl.String,
        "event_date": pl.Date,
        "published_at": pl.Datetime("us", "UTC"),
        **dict.fromkeys(columns, pl.String),
        "source": pl.String,
    }
    for api, columns in _TEXT.items()
}
SCHEMAS = {
    api: {**columns, "data_version": pl.String, "fetched_at": pl.Datetime("us", "UTC")}
    for api, columns in ROW_SCHEMAS.items()
}
PRIMARY_KEYS = {api: ["event_date", "event_id"] for api in ROW_SCHEMAS}
