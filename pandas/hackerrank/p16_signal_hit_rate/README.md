# Signal Hit Rate

Fraction of signals where sign(fwd return) matches direction.

## Specification

## P16 — Hit Rate After Signal (`solve_signal_hit_rate`)

**Input:** signals `time`, `symbol`, `direction` (+1/-1); forward returns `time`, `symbol`, `ret_fwd`.  
**Output:** float hit rate = fraction where sign(ret_fwd) == direction.

## Sample test case

```python
def test_perfect_hits(self):
        signals = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "B"], "direction": [1, -1]}
        )
        forward = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "B"], "ret_fwd": [0.01, -0.02]}
        )
        assert solve(signals, forward) == pytest.approx(1.0)
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/p16_signal_hit_rate
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
