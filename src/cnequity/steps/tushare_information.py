"""Optional natural-day feeds. No trading calendar or equity universe filter."""

from __future__ import annotations

from datetime import date, datetime, time, timedelta, timezone

import polars as pl

from cnequity.datasets.tushare import disclosures, information_catalog, news_feed, policy_feed
from cnequity.domain.market_time import SHANGHAI_TZ
from cnequity.orchestrator.outcomes import SourceUnavailableError
from cnequity.sources.tushare import TushareClient
from cnequity.steps.tushare_pages import day_run

INFORMATION_TABLES = {
    "news": "News flashes by publisher (Tushare)",
    "major_news": "Long-form news headlines by publisher (Tushare)",
    "cctv_news": "CCTV daily news segment titles (Tushare)",
    "monetary_policy": "PBoC monetary policy report links (Tushare)",
    "anns_d": "Issuer and fund announcement links (Tushare)",
    "idx_anns": "Index publisher notices (Tushare)",
    "npr": "National policy releases (Tushare)",
}

_FIELDS = {
    "news": "datetime,title,content",
    # Default fields are the tested headline catalog, without article bodies.
    "major_news": "",
    "anns_d": "ann_date,ts_code,name,title,url,rec_time",
    "idx_anns": "",
    "npr": "",
}
_CAP = {"news": 1500, "npr": 500, "major_news": 400}
_WINDOW_PARSERS = {
    "news": news_feed.parse,
    "npr": policy_feed.parse,
    "major_news": information_catalog.parse,
}
_MAJOR_PUBLISHERS = {
    "新华网",
    "凤凰财经",
    "同花顺",
    "新浪财经",
    "华尔街见闻",
    "中证网",
    "财新网",
    "第一财经",
    "财联社",
}
_PUBLISHERS = {
    "sina",
    "wallstreetcn",
    "10jqka",
    "eastmoney",
    "yuncaijing",
    "fenghuang",
    "jinrongjie",
    "cls",
    "yicai",
}


def _window(
    client: TushareClient, api: str, start: datetime, end: datetime, src: str
) -> pl.DataFrame:
    """Split capped responses by Shanghai clock. Do not assume offset works on a wire."""
    limit = min(client.config.tushare_session_page_size, _CAP[api])
    if limit < 2:
        raise ValueError("time windows require a session_page_size of at least 2")
    params = {
        "start_date": start.strftime("%Y-%m-%d %H:%M:%S"),
        "end_date": end.strftime("%Y-%m-%d %H:%M:%S"),
        "limit": limit,
    }
    if src:
        params["src"] = src
    fields = _FIELDS[api]
    if api == "npr" and client.config.tushare_policy_full_text:
        fields = "pubtime,title,pcode,puborg,ptype,url,content_html"
    names, rows = client.rows(api, params, fields)
    parse = _WINDOW_PARSERS[api]
    if api == "major_news" and names.count("src") == 1:
        # Some relays return the combined wire even for a named publisher.
        # Filter locally, but split capped windows by the original row count.
        column = names.index("src")
        selected = []
        for row in rows:
            if (
                len(row) != len(names)
                or not isinstance(row[column], str)
                or not row[column].strip()
            ):
                raise ValueError("major_news: missing publisher")
            if row[column].strip() == src:
                selected.append(row)
    else:
        selected = rows
    frame = parse(api, names, selected, start.date(), src=src)
    if frame.height:
        stamps = frame["published_at"]
        if (
            (stamps < start.astimezone(timezone.utc)) | (stamps > end.astimezone(timezone.utc))
        ).any():
            raise ValueError(f"{api}: publication outside the requested window")
    if len(rows) >= limit:
        seconds = int((end - start).total_seconds())
        if seconds < 2:
            raise ValueError(f"{api}: cannot resolve a capped time window")
        mid = start + timedelta(seconds=seconds // 2)
        # Both windows include the split second. Remove exact overlaps only.
        parts = [_window(client, api, a, b, src) for a, b in ((start, mid), (mid, end))]
        combined = pl.concat(parts).unique(maintain_order=True)
        if combined["event_id"].n_unique() != combined.height or not set(
            frame["event_id"]
        ).issubset(combined["event_id"]):
            raise ValueError(f"{api}: inconsistent split responses")
        return combined
    return frame


def information_run(api: str):
    def fetch(client: TushareClient, day: date) -> pl.DataFrame:
        if api in _CAP:
            if api == "npr":
                sources = [""]
            elif api == "major_news":
                sources = list(dict.fromkeys(client.config.tushare_major_news_sources))
                if not sources or not set(sources) <= _MAJOR_PUBLISHERS:
                    raise ValueError("major_news: invalid sources.tushare.major_news_sources")
            else:
                sources = list(dict.fromkeys(client.config.tushare_news_sources))
                if not sources or not set(sources) <= _PUBLISHERS:
                    raise ValueError("news: invalid sources.tushare.news_sources")
            start = datetime.combine(day, time.min, SHANGHAI_TZ)
            end = start + timedelta(days=1, seconds=-1)
            frames = []
            for src in sources:
                part = _window(client, api, start, end, src)
                if part.is_empty():
                    # A silent publisher must not settle coverage for the whole group.
                    raise SourceUnavailableError(f"{api}: no rows for {src or api} on {day}")
                frames.append(part)
            return pl.concat(frames)

        if api in {"cctv_news", "monetary_policy"}:
            day_text = day.strftime("%Y%m%d")
            params = (
                {"date": day_text}
                if api == "cctv_news"
                else {"start_date": day_text, "end_date": day_text}
            )
            fields = ",".join(information_catalog.FIELDS[api])
            names, rows = client.rows(api, params, fields)
            if api == "monetary_policy" and len(rows) >= 1000:
                raise ValueError("monetary_policy: capped daily response")
            return information_catalog.parse(api, names, rows, day)

        limit = min(client.config.tushare_session_page_size, 2000 if api == "anns_d" else 1000)
        names, rows = client.all_rows(
            api, {"ann_date": day.strftime("%Y%m%d")}, _FIELDS[api], page_size=limit
        )
        frame = disclosures.parse(api, names, rows, day)
        if len(rows) > limit and len(rows) != frame.height:
            raise ValueError(f"{api}: overlapping keys across pages")
        return frame

    return day_run(
        api,
        fetch,
        "event_date",
        sparse=api == "monetary_policy",
        # A stored publisher subset cannot establish coverage for another selection.
        scoped=api == "major_news",
    )
