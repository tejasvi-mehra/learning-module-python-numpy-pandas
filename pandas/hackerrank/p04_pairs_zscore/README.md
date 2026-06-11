# Pairs Spread Z-Score

OLS hedge ratio on full sample; rolling z-score of spread with lookback.

## Specification

## P04 — Pairs Spread Z-Score (`solve_pairs_zscore`)

**Input:** aligned price Series `leg_a`, `leg_b` (same DatetimeIndex).  
**Param:** `lookback` rolling window.  
**Output:** Series z-score of spread `leg_a - hedge_ratio * leg_b` where hedge_ratio = cov(a,b)/var(b) over full sample (OLS beta). Rolling mean/std with `lookback`.

## Sample test case

```python
def test_shape_and_finite_tail(self):
        idx = pd.date_range("2024-01-01", periods=50, freq="D")
        leg_a = pd.Series(np.linspace(100, 110, 50) + np.random.default_rng(0).normal(0, 0.1, 50), index=idx)
        leg_b = leg_a * 0.5 + 10
        z = solve(leg_a, leg_b, lookback=10)
        assert len(z) == 50
        assert z.iloc[-1] == pytest.approx(0, abs=0.5)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p04_pairs_zscore
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
