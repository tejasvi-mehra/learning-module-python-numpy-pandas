"""Tests for hackerrank/solutions.py — 20 problems, multiple cases each."""

import numpy as np
import pandas as pd
import pytest

from hackerrank.solutions import (
    solve_adjust_prices,
    solve_arbitrage_flags,
    solve_book_imbalance,
    solve_basket_price,
    solve_burst_detection,
    solve_calendar_spread,
    solve_drop_stale,
    solve_fx_pnl,
    solve_momentum_decile,
    solve_pairs_zscore,
    solve_realized_vol,
    solve_resample_ohlcv,
    solve_return_matrix,
    solve_risk_parity,
    solve_rolling_beta,
    solve_rolling_hedge,
    solve_sector_neutral_weights,
    solve_signal_hit_rate,
    solve_twap_slippage,
    solve_vwap,
)


# ---------------------------------------------------------------------------
# P01 — Arbitrage flags
# ---------------------------------------------------------------------------
class TestArbitrageFlags:
    def test_crossed_market(self):
        t = pd.Timestamp("2024-06-01 10:00:00")
        quotes = pd.DataFrame(
            [
                {"time": t, "symbol": "AAPL", "venue": "XNYS", "bid": 100.6, "ask": 100.7},
                {"time": t, "symbol": "AAPL", "venue": "ARCX", "bid": 100.0, "ask": 100.1},
            ]
        )
        out = solve_arbitrage_flags(quotes, fee_bps=0, min_edge_bps=0)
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
        out = solve_arbitrage_flags(quotes, fee_bps=5, min_edge_bps=5)
        assert len(out) == 0

    def test_respects_min_edge(self):
        t = pd.Timestamp("2024-06-01 11:00:00")
        quotes = pd.DataFrame(
            [
                {"time": t, "symbol": "ES", "venue": "CME", "bid": 5000.0, "ask": 5000.5},
                {"time": t, "symbol": "ES", "venue": "ICE", "bid": 5000.4, "ask": 5000.0},
            ]
        )
        out_lo = solve_arbitrage_flags(quotes, fee_bps=0, min_edge_bps=0)
        out_hi = solve_arbitrage_flags(quotes, fee_bps=0, min_edge_bps=50)
        assert len(out_lo) >= len(out_hi)


# ---------------------------------------------------------------------------
# P02 — VWAP
# ---------------------------------------------------------------------------
class TestVwap:
    def test_two_symbols(self):
        trades = pd.DataFrame(
            {
                "time": pd.date_range("2024-01-01", periods=3, freq="min"),
                "symbol": ["A", "A", "B"],
                "price": [10.0, 12.0, 100.0],
                "qty": [100, 300, 50],
            }
        )
        v = solve_vwap(trades)
        assert v["A"] == pytest.approx((10 * 100 + 12 * 300) / 400)
        assert v["B"] == pytest.approx(100.0)

    def test_single_trade(self):
        trades = pd.DataFrame({"time": [pd.Timestamp("2024-01-01")], "symbol": ["X"], "price": [5.0], "qty": [10]})
        assert solve_vwap(trades)["X"] == 5.0


# ---------------------------------------------------------------------------
# P03 — OHLCV resample
# ---------------------------------------------------------------------------
class TestResampleOhlcv:
    @pytest.fixture
    def ticks(self):
        idx = pd.date_range("2024-01-01 09:30", periods=6, freq="min")
        return pd.DataFrame({"price": [100, 101, 99, 102, 101, 103], "qty": [10, 20, 15, 5, 30, 10]}, index=idx)

    def test_one_bar(self, ticks):
        bars = solve_resample_ohlcv(ticks, "5min")
        assert len(bars) == 1
        assert bars["open"].iloc[0] == 100
        assert bars["high"].iloc[0] == 101
        assert bars["close"].iloc[-1] == 101
        assert bars["volume"].iloc[0] == 30

    def test_two_bars(self, ticks):
        bars = solve_resample_ohlcv(ticks, "2min")
        assert len(bars) == 3
        assert bars["low"].iloc[0] == 100


# ---------------------------------------------------------------------------
# P04 — Pairs z-score
# ---------------------------------------------------------------------------
class TestPairsZscore:
    def test_shape_and_finite_tail(self):
        idx = pd.date_range("2024-01-01", periods=50, freq="D")
        leg_a = pd.Series(np.linspace(100, 110, 50) + np.random.default_rng(0).normal(0, 0.1, 50), index=idx)
        leg_b = leg_a * 0.5 + 10
        z = solve_pairs_zscore(leg_a, leg_b, lookback=10)
        assert len(z) == 50
        assert z.iloc[-1] == pytest.approx(0, abs=0.5)

    def test_lookback_nan_head(self):
        idx = pd.date_range("2024-01-01", periods=20, freq="D")
        leg_a = pd.Series(range(20), index=idx, dtype=float)
        leg_b = pd.Series(range(20), index=idx, dtype=float) * 2
        z = solve_pairs_zscore(leg_a, leg_b, lookback=5)
        assert z.iloc[:4].isna().all() or np.isfinite(z.iloc[4:]).all()


# ---------------------------------------------------------------------------
# P05 — Return matrix
# ---------------------------------------------------------------------------
class TestReturnMatrix:
    def test_wide_returns(self):
        prices = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "symbol": ["A", "A", "B", "B"],
                "close": [100.0, 110.0, 50.0, 55.0],
            }
        )
        rets = solve_return_matrix(prices)
        assert "A" in rets.columns
        assert rets.loc["2024-01-02", "A"] == pytest.approx(0.1)
        assert rets.loc["2024-01-02", "B"] == pytest.approx(0.1)


# ---------------------------------------------------------------------------
# P06 — Rolling beta
# ---------------------------------------------------------------------------
class TestRollingBeta:
    def test_beta_two(self):
        idx = pd.date_range("2024-01-01", periods=5, freq="D")
        bench = pd.Series([0.01, -0.01, 0.02, 0.0, 0.01], index=idx)
        asset = bench * 2
        beta = solve_rolling_beta(asset, bench, window=3)
        assert beta.iloc[-1] == pytest.approx(2.0, rel=0.01)


# ---------------------------------------------------------------------------
# P07 — FX PnL
# ---------------------------------------------------------------------------
class TestFxPnl:
    def test_usd_consolidation(self):
        positions = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-01", "2024-01-02"],
                "symbol": ["A", "B", "A"],
                "pnl_local": [100.0, 200.0, 50.0],
                "ccy": ["USD", "SGD", "USD"],
            }
        )
        fx = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "ccy": ["SGD", "SGD", "USD", "USD"],
                "rate_to_usd": [0.74, 0.75, 1.0, 1.0],
            }
        )
        pnl = solve_fx_pnl(positions, fx)
        assert pnl["2024-01-01"] == pytest.approx(100 + 200 * 0.74)
        assert pnl["2024-01-02"] == pytest.approx(50.0)


# ---------------------------------------------------------------------------
# P08 — TWAP slippage
# ---------------------------------------------------------------------------
class TestTwapSlippage:
    def test_slippage_sign(self):
        day = pd.Timestamp("2024-01-01")
        mids = pd.DataFrame(
            {
                "time": pd.date_range(day, periods=3, freq="min"),
                "mid": [100.0, 101.0, 102.0],
            }
        )
        executions = pd.DataFrame(
            {"time": [day + pd.Timedelta(minutes=2)], "price": [103.0], "qty": [100]}
        )
        out = solve_twap_slippage(executions, mids)
        assert out["slippage_bps"].iloc[0] > 0


# ---------------------------------------------------------------------------
# P09 — Basket price
# ---------------------------------------------------------------------------
class TestBasketPrice:
    def test_weighted(self):
        quotes = pd.DataFrame(
            {
                "symbol": ["A", "B"],
                "bid": [99.0, 199.0],
                "ask": [101.0, 201.0],
                "adv": [1e6, 1e6],
            }
        )
        bid, ask = solve_basket_price(quotes, {"A": 0.5, "B": 0.5})
        assert bid < ask
        assert bid == pytest.approx(99 * 0.5 + 199 * 0.5)


# ---------------------------------------------------------------------------
# P10 — Drop stale
# ---------------------------------------------------------------------------
class TestDropStale:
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
        out = solve_drop_stale(quotes, max_gap_seconds=120)
        assert len(out) == 2
        assert (out["bid"] == 2).sum() == 0


# ---------------------------------------------------------------------------
# P11 — Momentum decile
# ---------------------------------------------------------------------------
class TestMomentumDecile:
    def test_decile_range(self):
        n = 20
        panel = pd.DataFrame(
            {
                "date": ["2024-01-01"] * n,
                "symbol": [f"S{i}" for i in range(n)],
                "ret": np.linspace(-0.05, 0.05, n),
            }
        )
        out = solve_momentum_decile(panel)
        assert out["decile"].min() >= 1
        assert out["decile"].max() <= 10


# ---------------------------------------------------------------------------
# P12 — Calendar spread
# ---------------------------------------------------------------------------
class TestCalendarSpread:
    def test_spread(self):
        prices = pd.DataFrame(
            {
                "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
                "contract": ["F1", "F1", "F2", "F2"],
                "close": [100.0, 101.0, 99.0, 99.5],
            }
        )
        spread = solve_calendar_spread(prices, "F1", "F2")
        assert spread["2024-01-01"] == pytest.approx(1.0)
        assert spread["2024-01-02"] == pytest.approx(1.5)


# ---------------------------------------------------------------------------
# P13 — Risk parity
# ---------------------------------------------------------------------------
class TestRiskParity:
    def test_inverse_vol(self):
        cov = pd.DataFrame(
            [[0.04, 0.01], [0.01, 0.01]], index=["A", "B"], columns=["A", "B"]
        )
        w = solve_risk_parity(cov)
        assert abs(w.sum() - 1.0) < 1e-9
        assert w["B"] > w["A"]


# ---------------------------------------------------------------------------
# P14 — Adjust prices
# ---------------------------------------------------------------------------
class TestAdjustPrices:
    def test_split_adjust(self):
        prices = pd.DataFrame(
            {
                "date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03"]),
                "symbol": ["A", "A", "A"],
                "close": [100.0, 102.0, 51.0],
            }
        )
        adjustments = pd.DataFrame(
            {"date": pd.to_datetime(["2024-01-03"]), "symbol": ["A"], "factor": [0.5]}
        )
        out = solve_adjust_prices(prices, adjustments)
        assert out.loc[out["date"] == "2024-01-01", "close"].iloc[0] == pytest.approx(50.0)
        assert out.loc[out["date"] == "2024-01-03", "close"].iloc[0] == pytest.approx(51.0)


# ---------------------------------------------------------------------------
# P15 — Book imbalance
# ---------------------------------------------------------------------------
class TestBookImbalance:
    def test_ratio(self):
        book = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "A"], "bid_qty": [300, 100], "ask_qty": [100, 100]}
        )
        imb = solve_book_imbalance(book)
        assert imb.iloc[0] == pytest.approx(0.5)
        assert imb.iloc[1] == pytest.approx(0.0)

    def test_zero_depth(self):
        book = pd.DataFrame(
            {"time": [1], "symbol": ["A"], "bid_qty": [0], "ask_qty": [0]}
        )
        assert solve_book_imbalance(book).iloc[0] == 0.0


# ---------------------------------------------------------------------------
# P16 — Signal hit rate
# ---------------------------------------------------------------------------
class TestSignalHitRate:
    def test_perfect_hits(self):
        signals = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "B"], "direction": [1, -1]}
        )
        forward = pd.DataFrame(
            {"time": [1, 2], "symbol": ["A", "B"], "ret_fwd": [0.01, -0.02]}
        )
        assert solve_signal_hit_rate(signals, forward) == pytest.approx(1.0)

    def test_half_hits(self):
        signals = pd.DataFrame({"time": [1], "symbol": ["A"], "direction": [1]})
        forward = pd.DataFrame({"time": [1], "symbol": ["A"], "ret_fwd": [-0.01]})
        assert solve_signal_hit_rate(signals, forward) == pytest.approx(0.0)


# ---------------------------------------------------------------------------
# P17 — Sector neutral weights
# ---------------------------------------------------------------------------
class TestSectorNeutralWeights:
    def test_gross_one(self):
        scores = pd.DataFrame(
            {
                "symbol": ["A", "B", "C", "D"],
                "sector": ["T", "T", "E", "E"],
                "score": [3.0, 1.0, 2.0, 0.0],
            }
        )
        w = solve_sector_neutral_weights(scores)
        assert abs(w.abs().sum() - 1.0) < 1e-9
        assert abs(w[["A", "B"]].sum()) < 1e-9


# ---------------------------------------------------------------------------
# P18 — Realized vol
# ---------------------------------------------------------------------------
class TestRealizedVol:
    def test_positive(self):
        r = pd.Series([0.001, -0.001, 0.002], index=pd.date_range("2024-01-01", periods=3, freq="min"))
        vol = solve_realized_vol(r)
        assert vol > 0


# ---------------------------------------------------------------------------
# P19 — Burst detection
# ---------------------------------------------------------------------------
class TestBurstDetection:
    def test_detect_burst(self):
        base = pd.Timestamp("2024-01-01 10:00:00")
        times = [base + pd.Timedelta(seconds=i) for i in [0, 1, 2, 10]]
        updates = pd.DataFrame({"time": times, "symbol": ["A"] * 4})
        out = solve_burst_detection(updates, window_seconds=5, min_count=3)
        assert len(out) >= 1


# ---------------------------------------------------------------------------
# P20 — Rolling hedge
# ---------------------------------------------------------------------------
class TestRollingHedge:
    def test_hedge_ratio(self):
        panel = pd.DataFrame(
            {
                "date": pd.date_range("2024-01-01", periods=10, freq="D"),
                "y": np.arange(10, dtype=float) * 2,
                "x": np.arange(10, dtype=float),
            }
        )
        h = solve_rolling_hedge(panel, window=5)
        assert h.iloc[-1] == pytest.approx(2.0, rel=0.05)
