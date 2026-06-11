"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    @pytest.fixture
    def ticks(self):
        idx = pd.date_range("2024-01-01 09:30", periods=6, freq="min")
        return pd.DataFrame({"price": [100, 101, 99, 102, 101, 103], "qty": [10, 20, 15, 5, 30, 10]}, index=idx)

    def test_one_bar(self, ticks):
        bars = solve(ticks, "5min")
        assert len(bars) == 1
        assert bars["open"].iloc[0] == 100
        assert bars["high"].iloc[0] == 101
        assert bars["close"].iloc[-1] == 101
        assert bars["volume"].iloc[0] == 30

    def test_two_bars(self, ticks):
        bars = solve(ticks, "2min")
        assert len(bars) == 3
        assert bars["low"].iloc[0] == 100
