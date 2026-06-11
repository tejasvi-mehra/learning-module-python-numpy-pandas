# Stale Quote Filter

Drop quote rows where gap from previous quote for symbol exceeds threshold.

## Specification

## P10 — Stale Quote Filter Before Signal (`solve_drop_stale`)

**Input:** quotes `time`, `symbol`, `bid`, `ask`; max gap seconds.  
**Output:** quotes with rows removed where time since previous quote for symbol exceeds threshold (keep first per symbol).

## Sample test case

```python
def test_removes_gap(self):
        quotes = pd.DataFrame(
            {
                "time": pd.to_datetime(
                    ["2024-01-01 10:00", "2024-01-01 10:10", "2024-01-01 10:00"]
                ),
                "symbol": ["A", "A", "B"],
                "bid": [1, 2, 3],
                "ask": [1.1, 2.1, 3.1],
            }
        )
        out = solve(quotes, max_gap_seconds=120)
        assert len(out) == 2
        assert (out["bid"] == 2).sum() == 0
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p10_drop_stale
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
