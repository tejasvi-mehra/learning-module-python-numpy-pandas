# Intraday OHLCV Bars

Resample tick data (price,qty indexed by time) to OHLCV bars.

## Specification

## P03 — Intraday OHLCV Bars (`solve_resample_ohlcv`)

**Input:** tick DataFrame indexed by `time` with `price`, `qty`.  
**Param:** `bar_freq` e.g. `"5min"`.  
**Output:** OHLCV bars: open=first, high=max, low=min, close=last, volume=sum(qty).

## Sample test case

```python
def test_one_bar(self, ticks):
        bars = solve(ticks, "5min")
        assert len(bars) == 1
        assert bars["open"].iloc[0] == 100
        assert bars["high"].iloc[0] == 101
        assert bars["close"].iloc[-1] == 101
        assert bars["volume"].iloc[0] == 30
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p03_resample_ohlcv
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
