"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_inverse_vol(self):
        cov = pd.DataFrame(
            [[0.04, 0.01], [0.01, 0.01]], index=["A", "B"], columns=["A", "B"]
        )
        w = solve(cov)
        assert abs(w.sum() - 1.0) < 1e-9
        assert w["B"] > w["A"]
