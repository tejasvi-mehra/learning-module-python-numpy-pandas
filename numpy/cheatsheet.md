# NumPy Cheatsheet — Python for Fintech

Snippet reference for market data, time series, joins, and vectorized math. See [learning/](./learning/) for 52 TDD drills.

---

## NumPy — Arrays & Creation

```python
import numpy as np

a = np.array([1, 2, 3])
a = np.zeros((m, n))              # float64
a = np.ones((m, n))
a = np.full((m, n), np.nan)       # missing values
a = np.arange(0, 10, 0.5)         # like range, step can be float
a = np.linspace(0, 1, 11)         # 11 evenly spaced points

# From pandas without copy issues
arr = df["col"].to_numpy()        # preferred in modern pandas
arr = df["col"].values            # still common; may be view or copy

a.shape, a.ndim, a.dtype, a.size
a.reshape(3, 4)                   # new shape, total size must match
a.ravel()                         # 1D view when possible
```

**Gotcha:** `np.array(list_of_arrays)` stacks 1D arrays into 2D; `[np.zeros(3)] * 5` shares the same inner array (same as Python lists).

---

## NumPy — Indexing & Boolean Masks

```python
a[0], a[-1], a[1:4], a[:, 0]      # slices are views
a[[0, 2, 2]]                      # fancy indexing → copy
a[a > 0]                          # boolean mask → 1D filtered values
a[np.where(a > 0, a, 0)]          # np.where(cond, x, y) element-wise

# 2D row/col select
rows = np.array([0, 2, 5])
cols = np.array([1, 1, 3])
a[rows, cols]                     # pairs (0,1), (2,1), (5,3)

# Set where condition holds
a[a < 0] = 0
np.putmask(a, a < 0, 0)
```

**Gotcha:** Chained fancy indexing `a[mask][0] = x` may not mutate original — assign in one step: `a[mask] = x`.

---

## NumPy — Vectorized Math

```python
a + b, a - b, a * b, a / b        # element-wise
a @ b                             # matrix multiply (2D)
np.dot(a, b)

np.sum(a), np.mean(a), np.std(a, ddof=1)   # sample std
np.min(a), np.max(a), np.argmin(a), np.argmax(a)
np.cumsum(a), np.cumprod(a)
np.percentile(a, [5, 95])

# Axis reductions — critical for return matrices (T x N)
np.sum(a, axis=0)    # sum down rows → per-column
np.mean(a, axis=1)   # mean across columns → per-row

np.abs(a)
np.sqrt(a)
np.log(a)            # NaN for non-positive
np.exp(a)
np.clip(a, lo, hi)

# Broadcast: (T,1) op (1,N) → (T,N) — e.g. demean cross-section
x = returns - returns.mean(axis=1, keepdims=True)
```

**Gotcha:** `/` is float division. Use `//` for integer floor. `np.log(0)` → `-inf`, `np.log(-1)` → `nan`.

---

## NumPy — Linear Algebra (Portfolio / Risk)

```python
np.linalg.inv(cov)                # avoid on ill-conditioned; prefer solve
np.linalg.solve(cov, mu)          # cov @ w = mu
w = np.linalg.lstsq(A, b, rcond=None)[0]

eigenvals, eigenvecs = np.linalg.eigh(cov)   # symmetric cov
np.corrcoef(x, y)
np.cov(x, y, ddof=1)

# Weighted dot
np.sum(w * returns, axis=1)       # portfolio return series
```

---

## NumPy — Random & Seeds (Reproducible Tests)

```python
rng = np.random.default_rng(42)
rng.normal(0, 0.01, size=(100, 5))
rng.integers(0, 100, size=10)

np.random.seed(42)                # legacy API; still seen in older code
```

---

## NumPy — NaN Handling

```python
np.isnan(a), np.isfinite(a)
np.nanmean(a), np.nansum(a), np.nanstd(a)
np.nan_to_num(a, nan=0.0, posinf=0.0, neginf=0.0)

# Replace inf
a = np.where(np.isfinite(a), a, np.nan)
```

**Gotcha:** `np.mean([1, np.nan, 3])` → `nan`. Use `np.nanmean`. Pandas `.mean()` skips NaN by default.

---

## NumPy — Stacking & Concat

```python
np.vstack([a, b])                 # rows
np.hstack([a, b])                 # columns (1D concat)
np.column_stack([a, b])
np.concatenate([a, b], axis=0)
np.tile(a, (3, 1))                # repeat rows
np.repeat(a, 3)                   # repeat each element
```

---

