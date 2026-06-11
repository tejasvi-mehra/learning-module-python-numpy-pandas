"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_wide_returns(self):
        prices = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "symbol": ["A", "A", "B", "B"],
                "close": [100.0, 110.0, 50.0, 55.0],
            }
        )
        rets = solve(prices)
        assert "A" in rets.columns
        assert rets.loc["2024-01-02", "A"] == pytest.approx(0.1)
        assert rets.loc["2024-01-02", "B"] == pytest.approx(0.1)
