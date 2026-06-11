"""Rolling Hedge Ratio — implement solve()."""
from __future__ import annotations

import numpy as np
import pandas as pd


def solve(panel: pd.DataFrame, window: int) -> pd.Series:
    """P20: Rolling OLS hedge ratio cov(y,x)/var(x)."""
    raise NotImplementedError

