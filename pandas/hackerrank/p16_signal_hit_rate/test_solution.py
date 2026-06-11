"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_perfect_hits(self):
        signals = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "B"], "direction": [1, -1]}
        )
        forward = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "B"], "ret_fwd": [0.01, -0.02]}
        )
        assert solve(signals, forward) == pytest.approx(1.0)

    def test_half_hits(self):
        signals = pd.DataFrame({"time": [1], "symbol": ["A"], "direction": [1]})
        forward = pd.DataFrame({"time": [1], "symbol": ["A"], "ret_fwd": [-0.01]})
        assert solve(signals, forward) == pytest.approx(0.0)
