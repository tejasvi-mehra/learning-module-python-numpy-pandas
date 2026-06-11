# Sector-Neutral Weights

Demean scores within sector; scale to unit gross leverage.

## Specification

## P17 — Sector-Neutral Weights (`solve_sector_neutral_weights`)

**Input:** scores `symbol`, `sector`, `score`; target gross leverage 1.  
**Output:** weights: demean scores within sector, scale so sum(abs(w)) = 1.

## Sample test case

```python
def test_gross_one(self):
        scores = pd.DataFrame(
            {
                "symbol": ["A", "B", "C", "D"],
                "sector": ["T", "T", "E", "E"],
                "score": [3.0, 1.0, 2.0, 0.0],
            }
        )
        w = solve(scores)
        assert abs(w.abs().sum() - 1.0) < 1e-9
        assert abs(w[["A", "B"]].sum()) < 1e-9
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p17_sector_neutral_weights
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
