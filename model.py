import numpy as np
import pandas as pd


def simulate():
    rng = np.random.default_rng(43)
    i = np.tile(np.arange(180), 24)
    price = np.tile(rng.uniform(9, 53, 180), 24) * rng.normal(1, 0.08, len(i))
    qty = rng.integers(0, 15, len(i))
    return pd.DataFrame(
        dict(
            source="Simulated",
            timestamp=pd.date_range("2025-01-01", periods=24, freq="W").repeat(180),
            upc="S" + pd.Series(i).astype(str),
            title="Volume " + pd.Series(i).astype(str),
            category=np.take(["Science", "Fiction", "History", "Art", "Travel"], i % 5),
            raw_price=["£%.2f" % x for x in price],
            rating=1 + i % 7 % 5,
            stock=qty,
        )
    )


def clean(raw, threshold):
    if not 0 < threshold <= 1:
        raise ValueError("Use a fractional alert limit above zero and at most one")
    f = raw.copy()
    f.timestamp = pd.to_datetime(f.timestamp, format="mixed", utc=True, errors="coerce")
    f["date"] = f.timestamp.dt.tz_localize(None).dt.normalize()
    f["gbp"] = pd.to_numeric(
        f.raw_price.astype(str).str.replace(r"[£,\sÂ]", "", regex=True), errors="coerce"
    )
    f.rating = pd.to_numeric(
        f.rating.astype(str).replace(
            dict(zip("One Two Three Four Five".split(), map(str, range(1, 6))))
        ),
        errors="coerce",
    )
    for c in ["category", "title", "upc"]:
        f[c] = f[c].astype("string").str.split().str.join(" ").replace("", pd.NA)
    f.category = f.category.fillna("Unknown").str.title()
    f.stock = pd.to_numeric(f.stock, errors="coerce")
    f["availability"] = np.select(
        [f.stock.gt(0), f.stock.eq(0)], ["In stock", "Sold out"], "Unknown"
    )
    good = (
        f.dropna(subset=["upc", "date", "title", "gbp"])
        .query("gbp>0 and 1<=rating<=5")
        .sort_values("timestamp", kind="stable")
        .drop_duplicates(["source", "upc", "date"], keep="last")
        .copy()
    )
    g = good.groupby(["source", "upc"])
    good["change"] = g.gbp.pct_change(fill_method=None)
    good["alert"] = (good.change.abs().round(12) >= threshold).astype(int)
    group = good.groupby(["source", "date", "category"]).gbp
    good["outlier"] = (
        (good.gbp - group.transform("mean")).abs() > 2 * group.transform("std")
    ).astype(int)
    good["segment"] = pd.cut(
        good.gbp, [0, 15, 35, np.inf], labels=["Budget", "Core", "Premium"]
    ).astype(str)
    good["key"] = good.source + "-" + good.upc
    good.timestamp = good.timestamp.dt.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    return good


def build(root, cfg):
    raw = simulate()
    raw.timestamp = raw.timestamp.astype(str)
    for name in ["Fixture", "Collected"]:
        file = root / (name + ".jsonl")
        if file.exists() and file.stat().st_size:
            raw = pd.concat(
                [raw, pd.read_json(file, lines=True, convert_dates=False, dtype={"upc": str})],
                ignore_index=True,
            )
    if not raw.source.isin(["Collected", "Simulated", "Fixture"]).all():
        raise ValueError("Unknown source")
    for col in ["url", "excluding", "tax", "availability_raw", "description", "reviews"]:
        if col not in raw:
            raw[col] = None
    for c in ["tax", "excluding"]:
        raw[c] = raw[c].astype("string")
    raw["reviews"] = pd.to_numeric(raw.reviews, errors="coerce").astype("Int64")
    f = clean(raw, cfg["alert"])
    f.loc[f.alert == 1].to_csv(root / "alerts.csv", index=False)
    runs = root / "runs.jsonl"
    errors = root / "errors.jsonl"

    def audit(file, cols):
        return (
            pd.read_json(file, lines=True, convert_dates=False)
            if file.exists()
            else pd.DataFrame(columns=cols.split())
        )

    quality = (
        pd.concat(
            [
                raw.groupby("source").size().rename("input_rows"),
                f.groupby("source").size().rename("accepted"),
            ],
            axis=1,
        )
        .fillna(0)
        .astype(int)
        .reset_index()
    )
    quality["removed"] = quality.input_rows - quality.accepted
    return dict(
        ProductPriceHistory=f,
        Products=f[["key", "title", "category"]].drop_duplicates("key", keep="last"),
        Categories=f[["category"]].drop_duplicates(),
        ProductAvailabilityHistory=f[["key", "date", "stock", "availability"]],
        ScrapingRuns=audit(runs, "source timestamp count reason failed"),
        ScrapingErrors=audit(errors, "source timestamp error"),
        DataQualityResults=quality,
    )
