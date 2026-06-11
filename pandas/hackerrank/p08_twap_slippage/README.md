# TWAP Benchmark Slippage

TWAP slippage in bps vs minute mids through execution time.

## Specification

## P08 — TWAP Benchmark Slippage (`solve_twap_slippage`)

**Input:** executions `time`, `price`, `qty`; minute bars with `time`, `mid`.  
**Output:** DataFrame per execution: `time`, `exec_price`, `twap`, `slippage_bps` where TWAP is average mid from bar start to execution minute inclusive, slippage = (exec_price - twap)/twap * 10000 (buy-side convention).

## Sample test case

```python
def test_slippage_sign(self):
        day = pd.Timestamp("2024-01-01")
        mids = pd.DataFrame(
            {
                "time": pd.date_range(day, periods=3, freq="min"),
                "mid": [100.0, 101.0, 102.0],
            }
        )
        executions = pd.DataFrame(
            {"time": [day + pd.Timedelta(minutes=2)], "price": [103.0], "qty": [100]}
        )
        out = solve(executions, mids)
        assert out["slippage_bps"].iloc[0] > 0
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p08_twap_slippage
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
