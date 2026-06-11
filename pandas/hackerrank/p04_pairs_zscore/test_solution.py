"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_shape_and_finite_tail(self):
        idx = pd.date_range("2024-01-01", periods=50, freq="D")
        leg_a = pd.Series(np.linspace(100, 110, 50) + np.random.default_rng(0).normal(0, 0.1, 50), index=idx)
        leg_b = leg_a * 0.5 + 10
        z = solve(leg_a, leg_b, lookback=10)
        assert len(z) == 50
        assert z.iloc[-1] == pytest.approx(0, abs=0.5)

    def test_lookback_nan_head(self):
        idx = pd.date_range("2024-01-01", periods=20, freq="D")
        leg_a = pd.Series(range(20), index=idx, dtype=float)
        leg_b = pd.Series(range(20), index=idx, dtype=float) * 2
        z = solve(leg_a, leg_b, lookback=5)
        assert z.iloc[:4].isna().all() or np.isfinite(z.iloc[4:]).all()
