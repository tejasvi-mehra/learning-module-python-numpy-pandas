# Realized Vol From Intraday Returns

Annualized realized vol from minute returns.

## Specification

## P18 — Realized Vol From Intraday Returns (`solve_realized_vol`)

**Input:** minute returns Series (DatetimeIndex).  
**Output:** annualized realized vol = sqrt(sum(r^2)) * sqrt(252 * 390) assuming 390 minute bars/day.

## Sample test case

```python
def test_positive(self):
        r = pd.Series([0.001, -0.001, 0.002], index=pd.date_range("2024-01-01", periods=3, freq="min"))
        vol = solve(r)
        assert vol > 0
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p18_realized_vol
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
