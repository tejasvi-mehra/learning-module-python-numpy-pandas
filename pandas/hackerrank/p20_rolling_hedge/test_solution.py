"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_hedge_ratio(self):
        panel = pd.DataFrame(
            {
                "date": pd.date_range("2024-01-01", periods=10, freq="D"),
                "y": np.arange(10, dtype=float) * 2,
                "x": np.arange(10, dtype=float),
            }
        )
        h = solve(panel, window=5)
        assert h.iloc[-1] == pytest.approx(2.0, rel=0.05)
