"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_ratio(self):
        book = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "A"], "bid_qty": [300, 100], "ask_qty": [100, 100]}
        )
        imb = solve(book)
        assert imb.iloc[0] == pytest.approx(0.5)
        assert imb.iloc[1] == pytest.approx(0.0)

    def test_zero_depth(self):
        book = pd.DataFrame(
            {"time": [1], "symbol": ["A"], "bid_qty": [0], "ask_qty": [0]}
        )
        assert solve(book).iloc[0] == 0.0
