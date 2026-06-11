"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_split_adjust(self):
        prices = pd.DataFrame(
            {
                "date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03"]),
                "symbol": ["A", "A", "A"],
                "close": [100.0, 102.0, 51.0],
            }
        )
        adjustments = pd.DataFrame(
            {"date": pd.to_datetime(["2024-01-03"]), "symbol": ["A"], "factor": [0.5]}
        )
        out = solve(prices, adjustments)
        assert out.loc[out["date"] == "2024-01-01", "close"].iloc[0] == pytest.approx(50.0)
        assert out.loc[out["date"] == "2024-01-03", "close"].iloc[0] == pytest.approx(51.0)
