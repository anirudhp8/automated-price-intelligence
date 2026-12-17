import json

from model import build


def test_mixed_sources(tmp_path):
    sample = dict(
        timestamp="2026-01-01T02:04:03+00:00",
        source="Fixture",
        upc="S0",
        title="Fixture",
        category="Art",
        rating="Four",
        stock="2",
        raw_price="£11",
    )
    (tmp_path / "Fixture.jsonl").write_text(
        json.dumps(sample) + "\n" + json.dumps(dict(sample, raw_price="£12")) + "\n"
    )
    data = build(tmp_path, {"alert": 0.1})
    prices = data["ProductPriceHistory"]
    fixture = prices[prices.source == "Fixture"]
    assert len(prices) == 4321
    assert fixture.gbp.tolist() == [12]
    assert fixture.change.isna().all()
    assert data["DataQualityResults"].removed.sum() == 1
