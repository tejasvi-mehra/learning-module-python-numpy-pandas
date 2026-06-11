"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_decile_range(self):
        n = 20
        panel = pd.DataFrame(
            {
                "date": ["2024-01-01"] * n,
                "symbol": [f"S{i}" for i in range(n)],
                "ret": np.linspace(-0.05, 0.05, n),
            }
        )
        out = solve(panel)
        assert out["decile"].min() >= 1
        assert out["decile"].max() <= 10
