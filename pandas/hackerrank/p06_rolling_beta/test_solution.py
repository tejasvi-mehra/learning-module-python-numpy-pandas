"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_beta_two(self):
        idx = pd.date_range("2024-01-01", periods=5, freq="D")
        bench = pd.Series([0.01, -0.01, 0.02, 0.0, 0.01], index=idx)
        asset = bench * 2
        beta = solve(asset, bench, window=3)
        assert beta.iloc[-1] == pytest.approx(2.0, rel=0.01)
