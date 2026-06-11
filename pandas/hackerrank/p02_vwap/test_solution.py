"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_two_symbols(self):
        trades = pd.DataFrame(
            {
                "time": pd.date_range("2024-01-01", periods=3, freq="min"),
                "symbol": ["A", "A", "B"],
                "price": [10.0, 12.0, 100.0],
                "qty": [100, 300, 50],
            }
        )
        v = solve(trades)
        assert v["A"] == pytest.approx((10 * 100 + 12 * 300) / 400)
        assert v["B"] == pytest.approx(100.0)

    def test_single_trade(self):
        trades = pd.DataFrame({"time": [pd.Timestamp("2024-01-01")], "symbol": ["X"], "price": [5.0], "qty": [10]})
        assert solve(trades)["X"] == 5.0
