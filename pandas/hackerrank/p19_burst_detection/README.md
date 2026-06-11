# Quote Burst Detection

Flag symbol/windows with excessive quote updates.

## Specification

## P19 — Quote Stuffing Detection (`solve_burst_detection`)

**Input:** updates `time`, `symbol`; window seconds, min count.  
**Output:** DataFrame of (symbol, window_start) where quote count in rolling window exceeds threshold.

## Sample test case

```python
def test_detect_burst(self):
        base = pd.Timestamp("2024-01-01 10:00:00")
        times = [base + pd.Timedelta(seconds=i) for i in [0, 1, 2, 10]]
        updates = pd.DataFrame({"time": times, "symbol": ["A"] * 4})
        out = solve(updates, window_seconds=5, min_count=3)
        assert len(out) >= 1
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p19_burst_detection
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
