# Order Book Imbalance

(bid_qty-ask_qty)/(bid_qty+ask_qty), zero depth → 0.

## Specification

## P15 — Order Book Imbalance Signal (`solve_book_imbalance`)

**Input:** L1 snapshots `time`, `symbol`, `bid_qty`, `ask_qty`.  
**Output:** Series imbalance = (bid_qty - ask_qty) / (bid_qty + ask_qty), handle zero depth as 0.

## Sample test case

```python
def test_ratio(self):
        book = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "A"], "bid_qty": [300, 100], "ask_qty": [100, 100]}
        )
        imb = solve(book)
        assert imb.iloc[0] == pytest.approx(0.5)
        assert imb.iloc[1] == pytest.approx(0.0)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p15_book_imbalance
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
