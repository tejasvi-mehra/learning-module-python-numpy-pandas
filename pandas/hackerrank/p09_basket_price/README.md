# Liquidity-Weighted Basket

Weighted basket bid/ask from component quotes and weights.

## Specification

## P09 — Liquidity-Weighted Basket (`solve_basket_price`)

**Input:** quotes `symbol`, `bid`, `ask`, `adv` (average daily volume).  
**Param:** weights dict symbol→target weight.  
**Output:** tuple `(basket_bid, basket_ask)` using mid weighted by min(adv, 1) * abs(weight) normalized.

## Sample test case

```python
def test_weighted(self):
        quotes = pd.DataFrame(
            {
                "symbol": ["A", "B"],
                "bid": [99.0, 199.0],
                "ask": [101.0, 201.0],
                "adv": [1e6, 1e6],
            }
        )
        bid, ask = solve(quotes, {"A": 0.5, "B": 0.5})
        assert bid < ask
        assert bid == pytest.approx(99 * 0.5 + 199 * 0.5)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p09_basket_price
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
