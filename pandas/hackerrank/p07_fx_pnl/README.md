# FX-Consolidated PnL

Convert local PnL to USD using daily FX rates; sum by date.

## Specification

## P07 — FX-Consolidated PnL (`solve_fx_pnl`)

**Input:** positions DataFrame `date`, `symbol`, `pnl_local`, `ccy`; fx rates `date`, `ccy`, `rate_to_usd`.  
**Output:** daily total USD PnL Series indexed by date.

## Sample test case

```python
def test_usd_consolidation(self):
        positions = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-01", "2024-01-02"],
                "symbol": ["A", "B", "A"],
                "pnl_local": [100.0, 200.0, 50.0],
                "ccy": ["USD", "SGD", "USD"],
            }
        )
        fx = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "ccy": ["SGD", "SGD", "USD", "USD"],
                "rate_to_usd": [0.74, 0.75, 1.0, 1.0],
            }
        )
        pnl = solve(positions, fx)
        assert pnl["2024-01-01"] == pytest.approx(100 + 200 * 0.74)
        assert pnl["2024-01-02"] == pytest.approx(50.0)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p07_fx_pnl
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
