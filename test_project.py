import sqlite3
from pathlib import Path

import openpyxl
import pandas as pd

root = Path("output")


def test_store():
    with sqlite3.connect(root / "analysis.db") as db:
        assert db.execute("pragma integrity_check").fetchone()[0] == "ok"
        assert db.execute("select count(*) from overview").fetchone()[0] > 100
        for query in Path("analytics.sql").read_text().split(";"):
            if query.strip():
                db.execute(query).fetchmany(3)


def test_workbook():
    wb = openpyxl.load_workbook(root / "report.xlsx", read_only=True, data_only=True)
    assert wb["Executive Summary"]["B2"].value > 100
    assert len(wb.sheetnames) >= 4
    wb.close()


def test_pages():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file("app.py", default_timeout=60).run()
    assert not app.exception
    for page in app.radio[0].options[1:]:
        app.radio[0].set_value(page).run()
        assert not app.exception
    app.radio[0].set_value(app.radio[0].options[0]).run()
    app.multiselect[0].select(app.multiselect[0].options[0]).run()
    assert not app.exception
    app.text_input[0].set_value("IMPOSSIBLE999").run()
    assert app.warning
    app.button[0].click().run()
    assert not app.exception and app.metric


def test_fixture():
    from scrapy.http import HtmlResponse

    from books import Books

    spider = Books()

    def response(file):
        return HtmlResponse(
            url="https://books.toscrape.com/" + file,
            body=Path("fixtures/" + file).read_bytes(),
            encoding="utf8",
        )

    assert next(spider.parse(response("index.html"))).url.endswith("book.html")
    book = next(spider.detail(response("book.html")))
    assert book["upc"] == "AB01" and book["stock"] == "3"
    from model import clean

    f = clean(pd.DataFrame([dict(book)] * 2), 0.1)
    assert len(f) == 1 and f.rating.iloc[0] == 4 and f.gbp.iloc[0] == 19.9


def test_change():
    from model import clean, simulate

    raw = simulate().iloc[[0, 180, 360, 540]].copy()
    raw.raw_price = ["£10", "£8", None, "bad"]
    f = clean(raw, 0.1)
    assert len(f) == 2 and f.alert.sum() == 1 and round(f.change.iloc[1], 2) == -0.2
    assert f.change.isna().sum() == 1
