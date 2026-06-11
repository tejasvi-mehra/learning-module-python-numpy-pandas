# Pandas Cheatsheet — Python for Fintech

## Pandas — Series & DataFrame Basics

```python
import pandas as pd

s = pd.Series([1, 2, 3], index=["a", "b", "c"], name="x")
df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
df = pd.read_csv("file.csv", parse_dates=["date"])
df.head(), df.tail(), df.info(), df.describe()
df.shape, df.columns, df.index, df.dtypes

df["col"]                         # Series
df[["a", "b"]]                    # DataFrame subset
df.loc[row_label, "col"]          # label-based
df.iloc[0, 1]                     # position-based
df.loc[df["price"] > 100]         # boolean filter rows
```

**Gotcha:** `df.loc[0:5]` includes index 5 (inclusive). `df.iloc[0:5]` is positional half-open [0,5).

---

## Pandas — Index & Time Series

```python
df = df.set_index("date").sort_index()
df.index = pd.to_datetime(df.index)

# Slice by date — label slice on DatetimeIndex
df["2024-01-01":"2024-01-31"]
df.loc["2024-01-05":]             # inclusive on both ends for labels

# Reindex to union / fill gaps
df.reindex(full_index)
df.asfreq("1min")                 # insert NaN for missing freq

# Time zone
df.index = df.index.tz_localize("UTC")
df.index = df.index.tz_convert("Asia/Singapore")
```

**Gotcha:** Always `sort_index()` before time slicing/resample. Unsorted DatetimeIndex can give wrong slices.

---

## Pandas — Selection & Assignment

```python
df.query("price > 100 and symbol == 'AAPL'")
df[df["symbol"].isin(["AAPL", "MSFT"])]

df.assign(spread=lambda d: d["ask"] - d["bid"])
df["ret"] = df["price"].pct_change()
df.loc[df["vol"] == 0, "price"] = np.nan   # conditional assign

# SettingWithCopyWarning — use .loc on the original df
df.loc[mask, "col"] = value
# NOT: subset = df[mask]; subset["col"] = value
```

**Gotcha:** `df[df["x"] > 0]["y"] = 1` often fails silently on a copy. Use single `.loc`: `df.loc[df["x"] > 0, "y"] = 1`.

---

## Pandas — Missing Data

```python
df.isna(), df.notna()
df.dropna()                       # drop any row with NaN
df.dropna(subset=["price"])
df.dropna(how="all")

df.fillna(0)
df.fillna(method="ffill")         # deprecated → use ffill()
df.ffill()                        # forward fill (carry last quote)
df.bfill()                        # backward fill

df.interpolate(method="time")     # time-weighted interp on DatetimeIndex
df["price"].fillna(df["price"].mean())
```

**Gotcha:** `ffill` on unsorted data propagates wrong quotes across time gaps. Sort first. Limit fills: `df.ffill(limit=5)`.

---

## Pandas — GroupBy (Aggregations by Symbol / Date)

```python
df.groupby("symbol")["volume"].sum()
df.groupby("symbol").agg(
    vwap=("price", lambda s: (s * df.loc[s.index, "volume"]).sum() / df.loc[s.index, "volume"].sum()),
    vol=("volume", "sum"),
)
df.groupby(["date", "symbol"])["close"].last()

# transform — same shape as original (rank within group, demean)
df["rank"] = df.groupby("date")["ret"].rank()
df["z"] = df.groupby("symbol")["ret"].transform(lambda s: (s - s.mean()) / s.std())

# filter groups
df.groupby("symbol").filter(lambda g: g["volume"].sum() > 1e6)
```

**Gotcha:** `groupby` drops NaN in grouping keys by default. Use `dropna=False` (pandas 1.1+) to keep them.

---

## Pandas — Merge / Join (Multi-Asset Tables)

```python
pd.merge(left, right, on="date", how="inner")   # inner, left, right, outer
pd.merge(a, b, on=["date", "symbol"], how="left")

pd.merge_asof(                   # time-aligned join (last known quote)
    trades.sort_values("time"),
    quotes.sort_values("time"),
    on="time",
    by="symbol",
    direction="backward",
)

df.join(other, on="key")         # index join if aligned
df.set_index("date").join(other.set_index("date"), how="outer")
```

**Gotcha:** `merge_asof` requires sorted `on` column. Duplicate keys in right table → undefined which row matches.

---

## Pandas — Concat & Append

```python
pd.concat([df1, df2], axis=0, ignore_index=True)   # stack rows
pd.concat([df1, df2], axis=1)                       # side-by-side columns
pd.concat([s1, s2], keys=["A", "B"])               # hierarchical index
```

**Gotcha:** `axis=1` aligns on index — misaligned indices create NaN columns. Align indexes first or use merge.

---

## Pandas — Reshape

```python
# Long → wide (prices per symbol as columns)
wide = df.pivot(index="date", columns="symbol", values="close")
wide = df.pivot_table(index="date", columns="symbol", values="close", aggfunc="last")

# Wide → long
long = wide.reset_index().melt(id_vars="date", var_name="symbol", value_name="close")

df.stack()                        # columns → rows (MultiIndex)
df.unstack()                      # inverse
```

**Gotcha:** `pivot` fails on duplicate (index, column) pairs — use `pivot_table` with `aggfunc`.

---

## Pandas — Resample (Bars / Aggregation)

```python
# DatetimeIndex required
ohlc = df["price"].resample("1h").ohlc()
bars = df.resample("5min").agg({"price": "last", "volume": "sum"})

# Custom — VWAP per bar
def vwap(g):
    return (g["price"] * g["volume"]).sum() / g["volume"].sum()

df.set_index("time").groupby("symbol").resample("1min").apply(vwap)
# Faster: pre-compute price*volume columns, then resample sum / sum
```

**Gotcha:** `resample` uses left-closed bins by default. Label vs closed semantics matter for bar timestamps.

---

## Pandas — Rolling / Expanding (Vol, Moving Averages)

```python
s.rolling(window=20, min_periods=10).mean()
s.rolling(20).std()
s.rolling(20).sum()

# Rolling on DataFrame — column-wise
df.rolling(20).mean()

# Time-based window (needs DatetimeIndex)
df.rolling("30D").mean()

s.expanding(min_periods=1).mean()
s.ewm(span=20, adjust=False).mean()    # exponential weighted
```

**Gotcha:** Default `rolling(N)` is **row count**, not calendar days. Use `rolling("30D")` for time-based on DatetimeIndex.

---

## Pandas — Shift / Diff / Pct Change (Returns)

```python
df["prev_close"] = df.groupby("symbol")["close"].shift(1)
df["ret"] = df.groupby("symbol")["close"].pct_change()
df["log_ret"] = np.log(df["close"]).groupby(df["symbol"]).diff()

# Cross-sectional lag — shift within date
df["lag_ret"] = df.groupby("date")["ret"].shift(1)
```

**Gotcha:** `pct_change()` first row per group is NaN. Don't forget `groupby(symbol)` before shift on panel data.

---

## Pandas — Rank / Sort (Cross-Sectional Signals)

```python
df.groupby("date")["ret"].rank(method="average", ascending=False)
df.sort_values(["date", "symbol"])
df.nlargest(5, "volume")
df.nsmallest(5, "spread")
```

---

## Pandas — Apply (Use Sparingly — Prefer Vectorization)

```python
df["abs_spread"] = df["spread"].abs()           # vectorized — fast
df.apply(np.sum, axis=0)                          # column sums
df.apply(lambda row: row["a"] + row["b"], axis=1) # slow row-wise

# Column-wise custom
df[["a", "b"]].apply(lambda col: col.max() - col.min())
```

**Gotcha:** Row-wise `apply` is slow on large tick data. Express logic with vectorized ops or `groupby.transform`.

---

## Pandas — dtypes & Memory (Large Tick Files)

```python
df["symbol"] = df["symbol"].astype("category")
df["price"] = df["price"].astype("float32")
pd.to_numeric(df["col"], errors="coerce")
pd.to_datetime(df["ts"], unit="ms", utc=True)
```

---

## Pandas — String Ops

```python
df["symbol"].str.upper()
df["ric"].str.replace(".", "-", regex=False)
df["venue"].str.contains("XNYS")
df["pair"].str.split("-", expand=True)
```

---

## Common Quant Patterns

```python
# Simple returns matrix from wide close prices
rets = close_wide.pct_change().iloc[1:]

# Spread between two legs
spread = df_a["price"].values - df_b["price"].values   # align indexes first!

# Align two Series on index
a, b = s1.align(s2, join="inner")
spread = a - b

# Cumulative PnL
pnl = (positions.shift(1) * returns).sum(axis=1).cumsum()

# Dollar-neutral weights
w = scores - scores.mean()
w = w / np.abs(w).sum()

# Z-score
z = (x - x.mean()) / x.std(ddof=1)

# Correlation matrix
corr = returns.corr()
cov = returns.cov()
```

---

## Performance Tips (Interview + Production)

| Prefer | Over |
|--------|------|
| Vectorized numpy/pandas | Python loops over rows |
| `merge` / `join` on keys | nested loops over symbols |
| `groupby.transform` | `groupby.apply` returning Series |
| `numexpr` / pre-multiply columns | lambda row apply |
| `category` dtype for symbols | repeated string compares |
| `to_numpy()` for hot loops | `.iterrows()` |

---

## Quick Gotcha Checklist

1. **SettingWithCopy** — assign with `.loc` on one expression.
2. **Panel data** — always `groupby("symbol")` before `shift` / `pct_change`.
3. **merge_asof** — sort by time; watch duplicate quote timestamps.
4. **pivot vs pivot_table** — duplicates need `aggfunc`.
5. **Rolling window units** — rows vs `"30D"` time window.
6. **NaN propagation** — arithmetic with NaN → NaN; plan `fillna` / `dropna`.
7. **Index alignment** — `s1 + s2` aligns on index; mismatches → NaN.
8. **Inclusive loc slices** on labels vs half-open iloc.
9. **Views vs copies** — numpy slices often views; chained indexing breaks.
10. **Timezone** — normalize to UTC for merges, convert for display.

---

## Interview Imports Boilerplate

```python
import numpy as np
import pandas as pd

pd.set_option("display.max_columns", 20)
pd.set_option("display.width", 120)
```

```python
# HackerRank-style stdin (when needed)
import sys
data = sys.stdin.read().strip().split("\n")
```
