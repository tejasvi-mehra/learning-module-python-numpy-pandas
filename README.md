# Python Learning — NumPy & Pandas for Fintech

A generic learning module for fintech work: cheatsheets, 104 drills, and 20 HackerRank-style practice problems (market data, time series, portfolios).

## Setup (virtual environment)

Create and use a venv at `python/.venv` (not committed):

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -U pip
pip install -r requirements.txt
```

Deactivate when done: `deactivate`

## Structure

| Path | Contents |
|------|----------|
| [numpy/](./numpy/) | NumPy cheatsheet + 52 learning drills |
| [pandas/](./pandas/) | Pandas cheatsheet + 52 learning drills + [hackerrank/](./pandas/hackerrank/) (20 problems) |
| [basics.md](./basics.md) | General Python LeetCode refresher |

## Learning drills (TDD)

```bash
source .venv/bin/activate
pytest numpy/learning/test_learning.py -v
pytest pandas/learning/test_learning.py -v
```

Edit `problems.py` in each folder until tests pass.

## HackerRank-style problems

Each problem lives in its own folder under `pandas/hackerrank/` with README, `solution.py`, tests, and `run.sh`.

```bash
cd pandas/hackerrank/p02_vwap
source ../../../.venv/bin/activate
pytest test_solution.py -v
# or
./run.sh
```

## Cheatsheets

- [numpy/cheatsheet.md](./numpy/cheatsheet.md)
- [pandas/cheatsheet.md](./pandas/cheatsheet.md)
