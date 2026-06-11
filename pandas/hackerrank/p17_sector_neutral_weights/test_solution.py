"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_gross_one(self):
        scores = pd.DataFrame(
            {
                "symbol": ["A", "B", "C", "D"],
                "sector": ["T", "T", "E", "E"],
                "score": [3.0, 1.0, 2.0, 0.0],
            }
        )
        w = solve(scores)
        assert abs(w.abs().sum() - 1.0) < 1e-9
        assert abs(w[["A", "B"]].sum()) < 1e-9
