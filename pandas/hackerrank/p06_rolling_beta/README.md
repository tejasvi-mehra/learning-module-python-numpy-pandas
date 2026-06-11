# Rolling Beta vs Benchmark

Rolling cov(asset,bench)/var(bench).

## Specification

## P06 — Rolling Beta vs Benchmark (`solve_rolling_beta`)

**Input:** asset returns Series, benchmark returns Series (aligned index).  
**Param:** `window`.  
**Output:** rolling beta = cov(asset, bench) / var(bench) over window.

## Sample test case

```python
def test_beta_two(self):
        idx = pd.date_range("2024-01-01", periods=5, freq="D")
        bench = pd.Series([0.01, -0.01, 0.02, 0.0, 0.01], index=idx)
        asset = bench * 2
        beta = solve(asset, bench, window=3)
        assert beta.iloc[-1] == pytest.approx(2.0, rel=0.01)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p06_rolling_beta
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
