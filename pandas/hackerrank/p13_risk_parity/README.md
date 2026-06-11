# Risk Parity Weights

Weights proportional to 1/vol normalized to sum 1.

## Specification

## P13 — Risk Parity Weights (`solve_risk_parity`)

**Input:** covariance matrix (DataFrame, symbols as index/columns).  
**Output:** Series of weights proportional to 1/vol, normalized to sum 1.

## Sample test case

```python
def test_inverse_vol(self):
        cov = pd.DataFrame(
            [[0.04, 0.01], [0.01, 0.01]], index=["A", "B"], columns=["A", "B"]
        )
        w = solve(cov)
        assert abs(w.sum() - 1.0) < 1e-9
        assert w["B"] > w["A"]
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p13_risk_parity
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
