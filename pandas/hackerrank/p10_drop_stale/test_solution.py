"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_removes_gap(self):
        quotes = pd.DataFrame(
            {
                "time": pd.to_datetime(
                    ["2024-01-01 10:00", "2024-01-01 10:10", "2024-01-01 10:00"]
                ),
                "symbol": ["A", "A", "B"],
                "bid": [1, 2, 3],
                "ask": [1.1, 2.1, 3.1],
            }
        )
        out = solve(quotes, max_gap_seconds=120)
        assert len(out) == 2
        assert (out["bid"] == 2).sum() == 0
