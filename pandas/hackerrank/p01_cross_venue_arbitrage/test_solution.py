"""Auto-generated tests — do not edit unless fixing test bugs."""
import numpy as np
import pandas as pd
import pytest
from solution import solve

class TestSolution:
    def test_crossed_market(self):
        t = pd.Timestamp("2024-06-01 10:00:00")
        quotes = pd.DataFrame(
            [
                {"time": t, "symbol": "AAPL", "venue": "XNYS", "bid": 100.6, "ask": 100.7},
                {"time": t, "symbol": "AAPL", "venue": "ARCX", "bid": 100.0, "ask": 100.1},
            ]
        )
        out = solve(quotes, fee_bps=0, min_edge_bps=0)
        assert len(out) == 1
        assert out.iloc[0]["symbol"] == "AAPL"
        assert out.iloc[0]["buy_venue"] == "ARCX"
        assert out.iloc[0]["sell_venue"] == "XNYS"
        assert out.iloc[0]["edge_bps"] > 0

    def test_no_opportunity(self):
        t = pd.Timestamp("2024-06-01 10:00:00")
        quotes = pd.DataFrame(
            [
                {"time": t, "symbol": "MSFT", "venue": "V1", "bid": 50.0, "ask": 50.1},
                {"time": t, "symbol": "MSFT", "venue": "V2", "bid": 49.9, "ask": 50.2},
            ]
        )
        out = solve(quotes, fee_bps=5, min_edge_bps=5)
        assert len(out) == 0

    def test_respects_min_edge(self):
        t = pd.Timestamp("2024-06-01 11:00:00")
        quotes = pd.DataFrame(
            [
                {"time": t, "symbol": "ES", "venue": "CME", "bid": 5000.0, "ask": 5000.5},
                {"time": t, "symbol": "ES", "venue": "ICE", "bid": 5000.4, "ask": 5000.0},
            ]
        )
        out_lo = solve(quotes, fee_bps=0, min_edge_bps=0)
        out_hi = solve(quotes, fee_bps=0, min_edge_bps=50)
        assert len(out_lo) >= len(out_hi)
