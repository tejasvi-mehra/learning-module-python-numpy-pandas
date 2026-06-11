# Cross-Venue Price Discrepancy

Detect cross-venue arbitrage after fees. Input: quotes (time,symbol,venue,bid,ask). Output: rows where max_bid>min_ask across venues and edge_bps exceeds fee_bps+min_edge_bps.

## Specification

## P01 — Cross-Venue Price Discrepancy (`solve_arbitrage_flags`)

**Context:** Same symbol quoted on two venues; flag timestamps where actionable spread exists after fees.

**Input:** DataFrame with columns `time`, `symbol`, `venue`, `bid`, `ask`.  
**Params:** `fee_bps` (round-trip cost in basis points on mid), `min_edge_bps` (minimum edge to flag).

**Output:** For each `(time, symbol)`, let `max_bid` / `sell_venue` be best bid across venues and `min_ask` / `buy_venue` be best ask across venues. Emit a row when `max_bid > min_ask` and `edge_bps = (max_bid - min_ask) / ((max_bid + min_ask) / 2) * 10000` exceeds `fee_bps + min_edge_bps`. Columns: `time`, `symbol`, `buy_venue`, `sell_venue`, `edge_bps`.

## Sample test case

```python
def test_crossed_market(self):
        t = pd.Timestamp("2024-06-01 10:00:00")
        quotes = pd.DataFrame(
            [
                {"time": t, "symbol": "AAPL", "venue": "XNYS", "bid": 100.6, "ask": 100.7},
                {"time": t, "symbol": "AAPL", "venue": "ARCX", "bid": 100.0, "ask": 100.1},
            ]
        )
        out = solve(quotes, fee_bps=0, min_edge_bps=0)
        assert len(out) == 1
        assert out.iloc[0]["symbol"] == "AAPL"
        assert out.iloc[0]["buy_venue"] == "ARCX"
        assert out.iloc[0]["sell_venue"] == "XNYS"
        assert out.iloc[0]["edge_bps"] > 0
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p01_cross_venue_arbitrage
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
