# Rolling Hedge Ratio

Rolling cov(y,x)/var(x) on panel.

## Specification

## P20 — Optimal Hedge Ratio Rolling (`solve_rolling_hedge`)

**Input:** long panel `date`, `y`, `x` (spread leg vs hedge).  
**Param:** `window`.  
**Output:** Series rolling hedge ratio cov(y,x)/var(x).

## Sample test case

```python
def test_hedge_ratio(self):
        panel = pd.DataFrame(
            {
                "date": pd.date_range("2024-01-01", periods=10, freq="D"),
                "y": np.arange(10, dtype=float) * 2,
                "x": np.arange(10, dtype=float),
            }
        )
        h = solve(panel, window=5)
        assert h.iloc[-1] == pytest.approx(2.0, rel=0.05)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p20_rolling_hedge
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
