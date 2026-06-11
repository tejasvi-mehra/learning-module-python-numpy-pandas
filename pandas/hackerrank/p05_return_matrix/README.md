# Multi-Asset Return Matrix

Long date,symbol,close → wide daily simple returns.

## Specification

## P05 — Multi-Asset Return Matrix (`solve_return_matrix`)

**Input:** long DataFrame `date`, `symbol`, `close`.  
**Output:** wide DataFrame of simple daily returns (rows=dates, cols=symbols), first date dropped.

## Sample test case

```python
def test_wide_returns(self):
        prices = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "symbol": ["A", "A", "B", "B"],
                "close": [100.0, 110.0, 50.0, 55.0],
            }
        )
        rets = solve(prices)
        assert "A" in rets.columns
        assert rets.loc["2024-01-02", "A"] == pytest.approx(0.1)
        assert rets.loc["2024-01-02", "B"] == pytest.approx(0.1)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p05_return_matrix
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
