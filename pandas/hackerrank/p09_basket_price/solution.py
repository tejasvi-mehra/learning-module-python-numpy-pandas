"""Liquidity-Weighted Basket — implement solve()."""
from __future__ import annotations

import numpy as np
import pandas as pd


def solve(
    quotes: pd.DataFrame, weights: dict[str, float]
) -> tuple[float, float]:
    """P09: Liquidity-weighted basket bid/ask."""
    raise NotImplementedError


