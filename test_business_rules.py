import json
from decimal import Decimal
from pathlib import Path

import pandas as pd
from scrapy.http import HtmlResponse

from books import Books
from model import build


def test_navigation_and_replay(tmp_path):
    page = HtmlResponse(
        url="https://books.toscrape.com/",
        body=b'<article><h3><a href="item.html">Item</a></h3></article><li class="next"><a href="page2.html">Next</a></li>',
        encoding="utf-8",
    )
    requests = list(Books().parse(page))
    assert [x.url.split("/")[-1] for x in requests] == ["item.html", "page2.html"]
    item = dict(
        upc="F",
        title="Fixture",
        category="Test",
        rating="Five",
        source="Fixture",
        timestamp="2025-02-01T00:00:00Z",
        stock=1,
        raw_price="£10",
    )
    file = tmp_path / "Fixture.jsonl"
    file.write_text(json.dumps(item) + "\n")
    first = build(tmp_path, {"alert": 0.1})["ProductPriceHistory"]
    with file.open("a") as target:
        print(json.dumps(item), file=target)
    second = build(tmp_path, {"alert": 0.1})["ProductPriceHistory"]
    pd.testing.assert_frame_equal(first.reset_index(drop=True), second.reset_index(drop=True))


def test_decimal_history():
    limit = Decimal(str(json.loads(Path("config.json").read_text())["alert"]))
    frame = pd.read_csv("output/ProductPriceHistory.csv", dtype={"upc": str})
    assert not frame.duplicated(["source", "upc", "date"]).any()
    previous = {}
    for r in frame.sort_values("date").itertuples():
        key = r.source, r.upc
        amount = Decimal(r.raw_price.replace("£", "").replace(",", "").strip())
        assert amount == Decimal(str(r.gbp))
        if key in previous:
            change = (amount - previous[key]) / previous[key]
            assert abs(float(change) - r.change) < 1e-10 and (abs(change) >= limit) == bool(r.alert)
        else:
            assert pd.isna(r.change) and not r.alert
        previous[key] = amount
    print(frame.groupby("source").alert.agg(["size", "sum"]))
