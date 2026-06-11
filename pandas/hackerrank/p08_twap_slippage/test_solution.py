"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_slippage_sign(self):
        day = pd.Timestamp("2024-01-01")
        mids = pd.DataFrame(
            {
                "time": pd.date_range(day, periods=3, freq="min"),
                "mid": [100.0, 101.0, 102.0],
            }
        )
        executions = pd.DataFrame(
            {"time": [day + pd.Timedelta(minutes=2)], "price": [103.0], "qty": [100]}
        )
        out = solve(executions, mids)
        assert out["slippage_bps"].iloc[0] > 0
