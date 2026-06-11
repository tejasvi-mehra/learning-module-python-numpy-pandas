"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_usd_consolidation(self):
        positions = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-01", "2024-01-02"],
                "symbol": ["A", "B", "A"],
                "pnl_local": [100.0, 200.0, 50.0],
                "ccy": ["USD", "SGD", "USD"],
            }
        )
        fx = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "ccy": ["SGD", "SGD", "USD", "USD"],
                "rate_to_usd": [0.74, 0.75, 1.0, 1.0],
            }
        )
        pnl = solve(positions, fx)
        assert pnl["2024-01-01"] == pytest.approx(100 + 200 * 0.74)
        assert pnl["2024-01-02"] == pytest.approx(50.0)
