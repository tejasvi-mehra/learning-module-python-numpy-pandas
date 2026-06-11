"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_detect_burst(self):
        base = pd.Timestamp("2024-01-01 10:00:00")
        times = [base + pd.Timedelta(seconds=i) for i in [0, 1, 2, 10]]
        updates = pd.DataFrame({"time": times, "symbol": ["A"] * 4})
        out = solve(updates, window_seconds=5, min_count=3)
        assert len(out) >= 1
