# Cross-Sectional Momentum Decile

Assign decile 1-10 per date by return rank.

## Specification

## P11 — Cross-Sectional Momentum Decile (`solve_momentum_decile`)

**Input:** panel `date`, `symbol`, `ret` (daily).  
**Output:** add `decile` 1–10 per date by `ret` rank (1=lowest decile, 10=highest). Handle ties with rank pct → ceil(pct*10).

## Sample test case

```python
def test_decile_range(self):
        n = 20
        panel = pd.DataFrame(
            {
                "date": ["2024-01-01"] * n,
                "symbol": [f"S{i}" for i in range(n)],
                "ret": np.linspace(-0.05, 0.05, n),
            }
        )
        out = solve(panel)
        assert out["decile"].min() >= 1
        assert out["decile"].max() <= 10
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p11_momentum_decile
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
