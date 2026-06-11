# Futures Calendar Spread

Front minus next contract close by date.

## Specification

## P12 — Futures Calendar Spread (`solve_calendar_spread`)

**Input:** prices `date`, `contract`, `close` for front and next contracts (contract like `ESZ4`, `ESH5`).  
**Output:** Series indexed by date of front - next spread (aligned dates only).

## Sample test case

```python
def test_spread(self):
        prices = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "contract": ["F1", "F1", "F2", "F2"],
                "close": [100.0, 101.0, 99.0, 99.5],
            }
        )
        spread = solve(prices, "F1", "F2")
        assert spread["2024-01-01"] == pytest.approx(1.0)
        assert spread["2024-01-02"] == pytest.approx(1.5)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p12_calendar_spread
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
