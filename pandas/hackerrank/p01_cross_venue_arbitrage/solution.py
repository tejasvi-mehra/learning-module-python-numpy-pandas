"""Cross-Venue Price Discrepancy — implement solve()."""
from __future__ import annotations

import numpy as np
import pandas as pd


def solve(
    quotes: pd.DataFrame, fee_bps: float, min_edge_bps: float
) -> pd.DataFrame:
    """
    P01: Detect cross-venue arbitrage opportunities after fees.
    See README.md P01.
    """
    raise NotImplementedError


