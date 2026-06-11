"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_weighted(self):
        quotes = pd.DataFrame(
            {
                "symbol": ["A", "B"],
                "bid": [99.0, 199.0],
                "ask": [101.0, 201.0],
                "adv": [1e6, 1e6],
            }
        )
        bid, ask = solve(quotes, {"A": 0.5, "B": 0.5})
        assert bid < ask
        assert bid == pytest.approx(99 * 0.5 + 199 * 0.5)
