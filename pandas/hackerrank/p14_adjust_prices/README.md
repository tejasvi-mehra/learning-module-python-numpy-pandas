# Corporate Action Adjustments

Apply adjustment factors to historical closes.

## Specification

## P14 — Merge Adjusted Corporate Actions (`solve_adjust_prices`)

**Input:** raw prices `date`, `symbol`, `close`; adjustments `date`, `symbol`, `factor` (multiply all prior closes on or before date).  
**Output:** fully adjusted close series in long format sorted by symbol, date.

## Sample test case

```python
def test_split_adjust(self):
        prices = pd.DataFrame(
            {
                "date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03"]),
                "symbol": ["A", "A", "A"],
                "close": [100.0, 102.0, 51.0],
            }
        )
        adjustments = pd.DataFrame(
            {"date": pd.to_datetime(["2024-01-03"]), "symbol": ["A"], "factor": [0.5]}
        )
        out = solve(prices, adjustments)
        assert out.loc[out["date"] == "2024-01-01", "close"].iloc[0] == pytest.approx(50.0)
        assert out.loc[out["date"] == "2024-01-03", "close"].iloc[0] == pytest.approx(51.0)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p14_adjust_prices
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
