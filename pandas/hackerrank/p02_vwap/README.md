# VWAP From Tick Trades

Per-symbol VWAP = sum(price*qty)/sum(qty).

## Specification

## P02 — VWAP From Tick Trades (`solve_vwap`)

**Input:** trades with `time`, `symbol`, `price`, `qty`.  
**Output:** Series indexed by `symbol` with VWAP per symbol: sum(price * qty) / sum(qty).

## Sample test case

```python
def test_two_symbols(self):
        trades = pd.DataFrame(
            {
                "time": pd.date_range("2024-01-01", periods=3, freq="min"),
                "symbol": ["A", "A", "B"],
                "price": [10.0, 12.0, 100.0],
                "qty": [100, 300, 50],
            }
        )
        v = solve(trades)
        assert v["A"] == pytest.approx((10 * 100 + 12 * 300) / 400)
        assert v["B"] == pytest.approx(100.0)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p02_vwap
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
