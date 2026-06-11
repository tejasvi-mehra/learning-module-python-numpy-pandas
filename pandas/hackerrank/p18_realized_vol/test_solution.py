"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_positive(self):
        r = pd.Series([0.001, -0.001, 0.002], index=pd.date_range("2024-01-01", periods=3, freq="min"))
        vol = solve(r)
        assert vol > 0
