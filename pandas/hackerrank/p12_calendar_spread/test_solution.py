"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_spread(self):
        prices = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "contract": ["F1", "F1", "F2", "F2"],
                "close": [100.0, 101.0, 99.0, 99.5],
            }
        )
        spread = solve(prices, "F1", "F2")
        assert spread["2024-01-01"] == pytest.approx(1.0)
        assert spread["2024-01-02"] == pytest.approx(1.5)
