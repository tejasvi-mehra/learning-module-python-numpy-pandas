#!/usr/bin/env python3
"""Generate numpy/, pandas/, and hackerrank problem folders."""
from __future__ import annotations

import shutil
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

NUMPY_CHEATSHEET_END = "## Pandas — Series & DataFrame Basics"
PANDAS_CHEATSHEET_START = "## Pandas — Series & DataFrame Basics"

OLD_CHEATSHEET = ROOT / "scripts" / "cheatsheet_combined.md"


def split_cheatsheet() -> tuple[str, str]:
    text = OLD_CHEATSHEET.read_text()
    idx = text.index(PANDAS_CHEATSHEET_START)
    numpy = text[:idx].replace(
        "See [learning/](./learning/) for short TDD drills and [hackerrank/](./hackerrank/) for full problems.",
        "See [learning/](./learning/) for 52 TDD drills.",
    )
    pandas = (
        "# Pandas Cheatsheet — Python for Fintech\n\n"
        + text[idx:].replace(
            "See [learning/](./learning/) for short TDD drills and [hackerrank/](./hackerrank/) for full problems.",
            "See [learning/](./learning/) for drills and [hackerrank/](./hackerrank/) for full problems.",
        )
    )
    numpy = numpy.replace(
        "# Pandas & NumPy Cheatsheet — Python for Fintech",
        "# NumPy Cheatsheet — Python for Fintech",
    )
    return numpy, pandas


# fmt: off
NUMPY_PROBLEMS = [
    ("np_zeros_2d", "def np_zeros_2d(rows: int, cols: int):", "Return a float64 matrix of shape (rows, cols) filled with 0.", "assert np_zeros_2d(2, 3).shape == (2, 3) and np_zeros_2d(2,3).sum()==0"),
    ("np_ones_1d", "def np_ones_1d(n: int):", "Return 1D array of length n filled with 1.0.", "np.testing.assert_array_equal(np_ones_1d(4), np.ones(4))"),
    ("np_arange_end", "def np_arange_end(start: int, stop: int, step: int):", "Return np.arange(start, stop, step).", "np.testing.assert_array_equal(np_arange_end(0,10,2), np.array([0,2,4,6,8]))"),
    ("np_linspace_inclusive", "def np_linspace_inclusive(start: float, stop: float, num: int):", "Return num evenly spaced points from start to stop inclusive.", "assert np_linspace_inclusive(0,1,5)[-1] == 1.0 and len(np_linspace_inclusive(0,1,5))==5"),
    ("np_reshape_2d", "def np_reshape_2d(arr, rows: int, cols: int):", "Return arr reshaped to (rows, cols).", "np.testing.assert_array_equal(np_reshape_2d(np.arange(6),2,3), np.arange(6).reshape(2,3))"),
    ("np_flatten", "def np_flatten(arr):", "Return 1D flattened copy of arr.", "np.testing.assert_array_equal(np_flatten(np.array([[1,2],[3,4]])), np.array([1,2,3,4]))"),
    ("np_get_column", "def np_get_column(matrix, col: int):", "Return column `col` from 2D matrix.", "np.testing.assert_array_equal(np_get_column(np.array([[1,2],[3,4]]), 1), np.array([2,4]))"),
    ("np_mask_positive", "def np_mask_positive(arr):", "Return elements > 0 only (1D).", "np.testing.assert_array_equal(np_mask_positive(np.array([-1,0,2,3])), np.array([2,3]))"),
    ("np_where_nonneg", "def np_where_nonneg(arr):", "Return arr with negative values replaced by 0 (same shape).", "np.testing.assert_array_equal(np_where_nonneg(np.array([-1.,2.])), np.array([0.,2.]))"),
    ("np_sum_axis0", "def np_sum_axis0(matrix):", "Sum down rows → 1D per-column sums.", "assert np_sum_axis0(np.array([[1,2],[3,4]])).tolist() == [4,6]"),
    ("np_mean_axis1", "def np_mean_axis1(matrix):", "Mean across columns → 1D per-row means.", "assert np_mean_axis1(np.array([[1,3],[2,4]])).tolist() == [2.,3.]"),
    ("np_std_sample", "def np_std_sample(arr):", "Sample std (ddof=1) of 1D arr.", "assert np_std_sample(np.array([2.,4.,4.,4.,5.,5.,7.,9.])) == pytest.approx(2.0)"),
    ("np_cumsum_1d", "def np_cumsum_1d(arr):", "Cumulative sum.", "np.testing.assert_array_equal(np_cumsum_1d(np.array([1,2,3])), np.array([1,3,6]))"),
    ("np_cumprod_1d", "def np_cumprod_1d(arr):", "Cumulative product.", "np.testing.assert_array_equal(np_cumprod_1d(np.array([1,2,3])), np.array([1,2,6]))"),
    ("np_argmax_index", "def np_argmax_index(arr):", "Index of maximum value.", "assert np_argmax_index(np.array([3,1,4,1])) == 2"),
    ("np_argmin_index", "def np_argmin_index(arr):", "Index of minimum value.", "assert np_argmin_index(np.array([3,1,4,1])) == 1"),
    ("np_clip_range", "def np_clip_range(arr, lo: float, hi: float):", "Clip values to [lo, hi].", "np.testing.assert_array_equal(np_clip_range(np.array([-1,5,2]),0,4), np.array([0,4,2]))"),
    ("np_add_row_vector", "def np_add_row_vector(matrix, row):", "Add 1D row vector to each row of matrix via broadcasting.", "np.testing.assert_array_equal(np_add_row_vector(np.ones((2,3)), np.array([1,2,3])), np.array([[2,3,4],[2,3,4]]))"),
    ("np_dot_1d", "def np_dot_1d(a, b):", "Dot product of two 1D arrays.", "assert np_dot_1d(np.array([1.,2.]), np.array([3.,4.])) == 11.0"),
    ("np_matmul_2d", "def np_matmul_2d(a, b):", "Matrix multiply two 2D arrays.", "np.testing.assert_array_equal(np_matmul_2d(np.array([[1,2]]), np.array([[3],[4]])), np.array([[11]]))"),
    ("np_outer", "def np_outer(a, b):", "Outer product of 1D arrays.", "np.testing.assert_array_equal(np_outer(np.array([1,2]), np.array([3,4])), np.array([[3,4],[6,8]]))"),
    ("np_column_stack_pair", "def np_column_stack_pair(a, b):", "Stack two 1D arrays as columns → (n,2).", "np.testing.assert_array_equal(np_column_stack_pair(np.array([1,2]), np.array([3,4])), np.array([[1,3],[2,4]]))"),
    ("np_vstack_arrays", "def np_vstack_arrays(a, b):", "Vertical stack two 2D arrays.", "assert np_vstack_arrays(np.array([[1]]), np.array([[2]])).shape == (2,1)"),
    ("np_hstack_arrays", "def np_hstack_arrays(a, b):", "Horizontal stack two 2D arrays.", "assert np_hstack_arrays(np.array([[1],[2]]), np.array([[3],[4]])).tolist() == [[1,3],[2,4]]"),
    ("np_concat_axis1", "def np_concat_axis1(a, b):", "Concatenate two 2D arrays along axis 1.", "assert np_concat_axis1(np.zeros((2,1)), np.ones((2,2))).shape == (2,3)"),
    ("np_tile_row", "def np_tile_row(row, n: int):", "Repeat row vector n times → (n, len(row)).", "assert np_tile_row(np.array([1,2]), 3).shape == (3,2)"),
    ("np_repeat_each", "def np_repeat_each(arr, repeats: int):", "Repeat each element `repeats` times.", "np.testing.assert_array_equal(np_repeat_each(np.array([1,2]), 2), np.array([1,1,2,2]))"),
    ("np_unique_sorted", "def np_unique_sorted(arr):", "Sorted unique values.", "np.testing.assert_array_equal(np_unique_sorted(np.array([3,1,2,1])), np.array([1,2,3]))"),
    ("np_unique_counts", "def np_unique_counts(arr):", "Return dict value→count for 1D int array.", "assert np_unique_counts(np.array([1,1,2])) == {1:2, 2:1}"),
    ("np_sort_desc", "def np_sort_desc(arr):", "Sort 1D array descending.", "np.testing.assert_array_equal(np_sort_desc(np.array([3,1,2])), np.array([3,2,1]))"),
    ("np_argsort_asc", "def np_argsort_asc(arr):", "Indices that sort arr ascending.", "np.testing.assert_array_equal(np_argsort_asc(np.array([3,1,2])), np.array([1,2,0]))"),
    ("np_median", "def np_median(arr):", "Median of 1D array.", "assert np_median(np.array([1.,3.,2.])) == 2.0"),
    ("np_nanmean_1d", "def np_nanmean_1d(arr):", "Mean ignoring NaN.", "assert np_nanmean_1d(np.array([1., np.nan, 3.])) == 2.0"),
    ("np_nansum_1d", "def np_nansum_1d(arr):", "Sum ignoring NaN.", "assert np_nansum_1d(np.array([1., np.nan, 3.])) == 4.0"),
    ("np_count_nan", "def np_count_nan(arr):", "Count NaN values.", "assert np_count_nan(np.array([1., np.nan, np.nan])) == 2"),
    ("np_nan_to_zero", "def np_nan_to_zero(arr):", "Replace NaN with 0, return float array.", "np.testing.assert_array_equal(np_nan_to_zero(np.array([1., np.nan])), np.array([1.,0.]))"),
    ("np_pearson_corr", "def np_pearson_corr(x, y):", "Pearson correlation of two 1D arrays.", "assert np_pearson_corr(np.array([1,2,3]), np.array([2,4,6])) == pytest.approx(1.0)"),
    ("np_sample_cov", "def np_sample_cov(x, y):", "Sample covariance (ddof=1) of x and y.", "assert np_sample_cov(np.array([1.,2.,3.]), np.array([2.,4.,6.])) == pytest.approx(2.0)"),
    ("np_diff_1d", "def np_diff_1d(arr):", "First difference, length n-1.", "np.testing.assert_array_equal(np_diff_1d(np.array([1,4,9])), np.array([3,5]))"),
    ("np_log_returns", "def np_log_returns(prices):", "Log returns ln(p_t/p_{t-1}), length n-1.", "r = np_log_returns(np.array([100.,110.])); assert len(r)==1 and r[0]==pytest.approx(np.log(1.1))"),
    ("np_simple_returns", "def np_simple_returns(prices):", "Simple returns p_t/p_{t-1}-1.", "assert np_simple_returns(np.array([100.,110.]))[0] == pytest.approx(0.1)"),
    ("np_l2_norm", "def np_l2_norm(arr):", "Euclidean norm of 1D array.", "assert np_l2_norm(np.array([3.,4.])) == 5.0"),
    ("np_solve_linear", "def np_solve_linear(A, b):", "Solve Ax=b for x.", "np.testing.assert_allclose(np_solve_linear(np.array([[2.,0.],[0.,3.]]), np.array([4.,6.])), np.array([2.,2.]))"),
    ("np_weighted_average", "def np_weighted_average(values, weights):", "sum(v*w)/sum(w).", "assert np_weighted_average(np.array([10.,20.]), np.array([1.,3.])) == 17.5"),
    ("np_normalize_weights", "def np_normalize_weights(w):", "Return w / sum(w).", "np.testing.assert_allclose(np_normalize_weights(np.array([1.,3.])), np.array([0.25,0.75]))"),
    ("np_demean", "def np_demean(arr):", "Subtract mean from arr.", "assert np_demean(np.array([1.,2.,3.])).sum() == pytest.approx(0)"),
    ("np_row_demean_matrix", "def np_row_demean_matrix(m):", "Subtract row mean from each row (keepdims broadcast).", "r = np_row_demean_matrix(np.array([[1,3],[5,7]])); assert r[0].sum()==0 and r[1].sum()==0"),
    ("np_pairwise_euclidean", "def np_pairwise_euclidean(a, b):", "||a-b|| for two 1D vectors.", "assert np_pairwise_euclidean(np.array([0.,0.]), np.array([3.,4.])) == 5.0"),
    ("np_meshgrid_coords", "def np_meshgrid_coords(x, y):", "Return tuple (X,Y) meshgrid from 1D x and y (indexing='ij').", "X,Y=np_meshgrid_coords(np.array([0,1]), np.array([10,20])); assert X.shape==(2,2) and X[0,0]==0 and Y[0,0]==10"),
    ("np_digitize_bins", "def np_digitize_bins(arr, bins):", "Return bin indices np.digitize(arr, bins).", "np.testing.assert_array_equal(np_digitize_bins(np.array([1.5,3.0]), np.array([1,2,3])), np.array([2,3]))"),
    ("np_select_piecewise", "def np_select_piecewise(arr):", "Return arr with x<0→-1, x==0→0, x>0→1 using np.select.", "np.testing.assert_array_equal(np_select_piecewise(np.array([-1,0,2])), np.array([-1,0,1]))"),
    ("np_ewma", "def np_ewma(arr, alpha: float):", "EWMA: y[0]=arr[0]; y[t]=alpha*arr[t]+(1-alpha)*y[t-1].", "out=np_ewma(np.array([1.,2.,3.]), 0.5); assert out[1]==pytest.approx(1.5)"),
]

PANDAS_PROBLEMS = [
    ("pd_filter_volume", "def pd_filter_volume(df: pd.DataFrame, min_vol: float) -> pd.DataFrame:", "Return rows with volume >= min_vol.", "df=pd.DataFrame({'symbol':['A','B'],'volume':[100,50]}); assert len(pd_filter_volume(df,75))==1"),
    ("pd_select_cols", "def pd_select_cols(df: pd.DataFrame, cols: list) -> pd.DataFrame:", "Return df with only listed columns.", "df=pd.DataFrame({'a':[1],'b':[2],'c':[3]}); assert list(pd_select_cols(df,['a','c']).columns)==['a','c']"),
    ("pd_loc_symbol", "def pd_loc_symbol(df: pd.DataFrame, symbol: str) -> pd.DataFrame:", "Filter rows where symbol equals value.", "df=pd.DataFrame({'symbol':['A','B'],'x':[1,2]}); assert len(pd_loc_symbol(df,'A'))==1"),
    ("pd_iloc_first_n", "def pd_iloc_first_n(df: pd.DataFrame, n: int) -> pd.DataFrame:", "Return first n rows.", "df=pd.DataFrame({'x':[1,2,3]}); assert len(pd_iloc_first_n(df,2))==2"),
    ("pd_query_price", "def pd_query_price(df: pd.DataFrame, threshold: float) -> pd.DataFrame:", "Return rows with price > threshold using .query.", "df=pd.DataFrame({'price':[10,20]}); assert len(pd_query_price(df,15))==1"),
    ("pd_assign_mid", "def pd_assign_mid(df: pd.DataFrame) -> pd.DataFrame:", "Add column mid = (bid+ask)/2.", "df=pd.DataFrame({'bid':[99],'ask':[101]}); assert pd_assign_mid(df)['mid'].iloc[0]==100"),
    ("pd_sort_by_volume", "def pd_sort_by_volume(df: pd.DataFrame, ascending: bool = False) -> pd.DataFrame:", "Sort by volume.", "df=pd.DataFrame({'volume':[1,3,2]}); assert pd_sort_by_volume(df).iloc[0]['volume']==3"),
    ("pd_drop_dup_symbol", "def pd_drop_dup_symbol(df: pd.DataFrame) -> pd.DataFrame:", "Drop duplicate symbols keeping first.", "df=pd.DataFrame({'symbol':['A','A','B'],'x':[1,2,3]}); assert len(pd_drop_dup_symbol(df))==2"),
    ("pd_rename_col", "def pd_rename_col(df: pd.DataFrame, mapping: dict) -> pd.DataFrame:", "Rename columns via mapping.", "df=pd.DataFrame({'old':[1]}); assert 'new' in pd_rename_col(df,{'old':'new'}).columns"),
    ("pd_set_date_index", "def pd_set_date_index(df: pd.DataFrame, col: str) -> pd.DataFrame:", "Set col as DatetimeIndex, sorted.", "df=pd.DataFrame({'date':['2024-01-02','2024-01-01'],'x':[1,2]}); assert pd_set_date_index(df,'date').index[0]==pd.Timestamp('2024-01-01')"),
    ("pd_merge_inner_date", "def pd_merge_inner_date(left, right) -> pd.DataFrame:", "Inner merge on date.", "l=pd.DataFrame({'date':['d1'],'a':[1]}); r=pd.DataFrame({'date':['d1'],'b':[2]}); assert 'b' in pd_merge_inner_date(l,r).columns"),
    ("pd_merge_left_symbol", "def pd_merge_left_symbol(trades, ref) -> pd.DataFrame:", "Left merge on symbol.", "t=pd.DataFrame({'symbol':['A','B'],'q':[1,2]}); r=pd.DataFrame({'symbol':['A'],'name':['aa']}); assert pd.isna(pd_merge_left_symbol(t,r).iloc[1]['name'])"),
    ("pd_concat_rows", "def pd_concat_rows(df1, df2) -> pd.DataFrame:", "Stack rows, ignore_index=True.", "assert len(pd_concat_rows(pd.DataFrame({'x':[1]}), pd.DataFrame({'x':[2]})))==2"),
    ("pd_concat_cols", "def pd_concat_cols(df1, df2) -> pd.DataFrame:", "Concat side-by-side on axis=1.", "a=pd.DataFrame({'x':[1]}); b=pd.DataFrame({'y':[2]}); assert set(pd_concat_cols(a,b).columns)=={'x','y'}"),
    ("pd_pivot_close", "def pd_pivot_close(df: pd.DataFrame) -> pd.DataFrame:", "Pivot date x symbol close prices.", "df=pd.DataFrame({'date':['d1','d1'],'symbol':['A','B'],'close':[1,2]}); assert pd_pivot_close(df).loc['d1','A']==1"),
    ("pd_melt_prices", "def pd_melt_prices(wide: pd.DataFrame) -> pd.DataFrame:", "Melt wide price matrix to long symbol/close.", "w=pd.DataFrame({'A':[1],'B':[2]}, index=['d1']); out=pd_melt_prices(w.reset_index().rename(columns={'index':'date'})); assert 'symbol' in out.columns"),
    ("pd_group_sum_volume", "def pd_group_sum_volume(df: pd.DataFrame) -> pd.Series:", "Sum volume by symbol.", "df=pd.DataFrame({'symbol':['A','A'],'volume':[10,20]}); assert pd_group_sum_volume(df)['A']==30"),
    ("pd_group_mean_price", "def pd_group_mean_price(df: pd.DataFrame) -> pd.Series:", "Mean price by symbol.", "df=pd.DataFrame({'symbol':['A','A'],'price':[10,20]}); assert pd_group_mean_price(df)['A']==15"),
    ("pd_group_demean_ret", "def pd_group_demean_ret(df: pd.DataFrame) -> pd.DataFrame:", "Add ret_dm = ret - mean(ret) per date.", "df=pd.DataFrame({'date':['d1','d1'],'ret':[0.1,0.3]}); assert pd_group_demean_ret(df)['ret_dm'].sum()==pytest.approx(0)"),
    ("pd_group_filter_liquid", "def pd_group_filter_liquid(df: pd.DataFrame, min_total: float) -> pd.DataFrame:", "Keep symbols whose total volume >= min_total.", "df=pd.DataFrame({'symbol':['A','A','B'],'volume':[100,100,10]}); assert set(pd_group_filter_liquid(df,150)['symbol'])=={'A'}"),
    ("pd_group_nunique_dates", "def pd_group_nunique_dates(df: pd.DataFrame) -> pd.Series:", "Count unique dates per symbol.", "df=pd.DataFrame({'symbol':['A','A','B'],'date':['d1','d2','d1']}); assert pd_group_nunique_dates(df)['A']==2"),
    ("pd_ffill_close", "def pd_ffill_close(df: pd.DataFrame) -> pd.DataFrame:", "Forward-fill close per symbol sorted by date.", "df=pd.DataFrame({'date':pd.to_datetime(['2024-01-01','2024-01-02']),'symbol':['A','A'],'close':[1.,np.nan]}); assert pd_ffill_close(df)['close'].iloc[1]==1"),
    ("pd_bfill_close", "def pd_bfill_close(df: pd.DataFrame) -> pd.DataFrame:", "Backward-fill close per symbol.", "df=pd.DataFrame({'date':pd.to_datetime(['2024-01-01','2024-01-02']),'symbol':['A','A'],'close':[np.nan,2.]}); assert pd_bfill_close(df)['close'].iloc[0]==2"),
    ("pd_fillna_zero", "def pd_fillna_zero(df: pd.DataFrame, col: str) -> pd.DataFrame:", "Fill col NaN with 0.", "df=pd.DataFrame({'x':[1.,np.nan]}); assert pd_fillna_zero(df,'x')['x'].iloc[1]==0"),
    ("pd_dropna_price", "def pd_dropna_price(df: pd.DataFrame) -> pd.DataFrame:", "Drop rows where price is NaN.", "df=pd.DataFrame({'price':[1.,np.nan]}); assert len(pd_dropna_price(df))==1"),
    ("pd_pct_change_close", "def pd_pct_change_close(df: pd.DataFrame) -> pd.DataFrame:", "Add ret = groupby symbol pct_change on close.", "df=pd.DataFrame({'symbol':['A','A'],'close':[100,110]}); assert pd_pct_change_close(df)['ret'].iloc[1]==pytest.approx(0.1)"),
    ("pd_shift_close", "def pd_shift_close(df: pd.DataFrame, lag: int) -> pd.DataFrame:", "Add prev_close = close shifted by lag per symbol.", "df=pd.DataFrame({'symbol':['A','A'],'close':[1,2]}); assert pd_shift_close(df,1)['prev_close'].iloc[1]==1"),
    ("pd_diff_close", "def pd_diff_close(df: pd.DataFrame) -> pd.DataFrame:", "Add chg = close diff per symbol.", "df=pd.DataFrame({'symbol':['A','A'],'close':[10,13]}); assert pd_diff_close(df)['chg'].iloc[1]==3"),
    ("pd_rolling_mean_3", "def pd_rolling_mean_3(s: pd.Series) -> pd.Series:", "Rolling mean window=3 min_periods=3.", "s=pd.Series([1.,2.,3.,4.]); assert pd_rolling_mean_3(s).iloc[2]==2"),
    ("pd_rolling_std_5", "def pd_rolling_std_5(s: pd.Series) -> pd.Series:", "Rolling std ddof=1 window=5 min_periods=5.", "s=pd.Series([1.,2.,3.,4.,5.]); assert pd_rolling_std_5(s).iloc[4]==pytest.approx(s.std(ddof=1))"),
    ("pd_ewm_mean_span", "def pd_ewm_mean_span(s: pd.Series, span: int) -> pd.Series:", "EWM mean adjust=False.", "s=pd.Series([1.,2.,3.]); assert len(pd_ewm_mean_span(s,2))==3"),
    ("pd_expanding_sum", "def pd_expanding_sum(s: pd.Series) -> pd.Series:", "Expanding sum.", "s=pd.Series([1,2,3]); assert pd_expanding_sum(s).iloc[-1]==6"),
    ("pd_resample_daily_sum", "def pd_resample_daily_sum(s: pd.Series) -> pd.Series:", "Resample sum to daily (DatetimeIndex).", "s=pd.Series([1,2], index=pd.date_range('2024-01-01', periods=2, freq='h')); assert pd_resample_daily_sum(s).iloc[0]==3"),
    ("pd_resample_daily_last", "def pd_resample_daily_last(s: pd.Series) -> pd.Series:", "Resample last value daily.", "s=pd.Series([1,2], index=pd.date_range('2024-01-01', periods=2, freq='h')); assert pd_resample_daily_last(s).iloc[0]==2"),
    ("pd_merge_asof_trade", "def pd_merge_asof_trade(trades, quotes) -> pd.DataFrame:", "merge_asof backward on time by symbol attach bid,ask.", "tr=pd.DataFrame({'time':pd.to_datetime(['2024-01-01 10:00:30']),'symbol':['A'],'qty':[1]}); qu=pd.DataFrame({'time':pd.to_datetime(['2024-01-01 10:00:00']),'symbol':['A'],'bid':[9],'ask':[10]}); assert pd_merge_asof_trade(tr,qu)['bid'].iloc[0]==9"),
    ("pd_rank_ret_by_date", "def pd_rank_ret_by_date(df: pd.DataFrame) -> pd.DataFrame:", "Add rank of ret within date ascending.", "df=pd.DataFrame({'date':['d1','d1'],'ret':[0.1,0.3]}); assert pd_rank_ret_by_date(df).loc[df['ret']==0.3,'rank'].iloc[0]==2"),
    ("pd_nlargest_volume", "def pd_nlargest_volume(df: pd.DataFrame, n: int) -> pd.DataFrame:", "Top n rows by volume.", "df=pd.DataFrame({'volume':[1,3,2]}); assert pd_nlargest_volume(df,1)['volume'].iloc[0]==3"),
    ("pd_nsmallest_spread", "def pd_nsmallest_spread(df: pd.DataFrame, n: int) -> pd.DataFrame:", "Smallest n by spread column.", "df=pd.DataFrame({'spread':[0.5,0.1,0.3]}); assert pd_nsmallest_spread(df,1)['spread'].iloc[0]==0.1"),
    ("pd_value_counts_symbol", "def pd_value_counts_symbol(df: pd.DataFrame) -> pd.Series:", "value_counts of symbol.", "df=pd.DataFrame({'symbol':['A','A','B']}); assert pd_value_counts_symbol(df)['A']==2"),
    ("pd_crosstab_sector_side", "def pd_crosstab_sector_side(df: pd.DataFrame) -> pd.DataFrame:", "Crosstab of sector vs side.", "df=pd.DataFrame({'sector':['T','T','E'],'side':['B','S','B']}); assert pd_crosstab_sector_side(df).shape[0]>=1"),
    ("pd_cut_vol_bins", "def pd_cut_vol_bins(s: pd.Series, bins: int) -> pd.Series:", "pd.cut into equal-width bins labels=False.", "s=pd.Series([1,2,3,4,5,6,7,8,9,10]); assert len(pd_cut_vol_bins(s,5).dropna())==10"),
    ("pd_qcut_retiles", "def pd_qcut_retiles(s: pd.Series, q: int) -> pd.Series:", "Quantile bins qcut labels=False.", "s=pd.Series(range(10)); assert pd_qcut_retiles(s,5).nunique()==5"),
    ("pd_str_upper_symbol", "def pd_str_upper_symbol(df: pd.DataFrame) -> pd.DataFrame:", "Uppercase symbol column.", "df=pd.DataFrame({'symbol':['aapl']}); assert pd_str_upper_symbol(df)['symbol'].iloc[0]=='AAPL'"),
    ("pd_str_contains_venue", "def pd_str_contains_venue(df: pd.DataFrame, pat: str) -> pd.DataFrame:", "Filter venue str.contains.", "df=pd.DataFrame({'venue':['XNYS','ARCX']}); assert len(pd_str_contains_venue(df,'NYSE'))==1"),
    ("pd_to_datetime_col", "def pd_to_datetime_col(df: pd.DataFrame, col: str) -> pd.DataFrame:", "Parse col to datetime.", "df=pd.DataFrame({'d':['2024-01-01']}); assert pd.api.types.is_datetime64_any_dtype(pd_to_datetime_col(df,'d')['d'])"),
    ("pd_to_numeric_coerce", "def pd_to_numeric_coerce(s: pd.Series) -> pd.Series:", "to_numeric errors=coerce.", "s=pd.Series(['1','x','3']); assert pd.isna(pd_to_numeric_coerce(s).iloc[1])"),
    ("pdastype_category", "def pdastype_category(df: pd.DataFrame, col: str) -> pd.DataFrame:", "Cast col to category.", "df=pd.DataFrame({'symbol':['A','B']}); assert pdastype_category(df,'symbol')['symbol'].dtype.name=='category'"),
    ("pd_stack_unstack", "def pd_stack_unstack(wide: pd.DataFrame) -> pd.DataFrame:", "stack columns to long Series then reset_index.", "w=pd.DataFrame({'A':[1],'B':[2]}, index=['d1']); assert len(pd_stack_unstack(w))==2"),
    ("pd_corr_returns", "def pd_corr_returns(wide_rets: pd.DataFrame) -> pd.DataFrame:", "Correlation matrix of columns.", "w=pd.DataFrame({'A':[0.1,-0.1],'B':[0.1,-0.1]}); assert pd_corr_returns(w).loc['A','B']==pytest.approx(1)"),
    ("pd_cov_returns", "def pd_cov_returns(wide_rets: pd.DataFrame) -> pd.DataFrame:", "Covariance matrix.", "w=pd.DataFrame({'A':[1.,2.],'B':[1.,2.]}); assert pd_cov_returns(w).loc['A','B']==pytest.approx(0.5)"),
    ("pd_between_filter", "def pd_between_filter(df: pd.DataFrame, col: str, lo, hi) -> pd.DataFrame:", "Rows where col between lo and hi inclusive.", "df=pd.DataFrame({'x':[1,5,9]}); assert len(pd_between_filter(df,'x',4,8))==1"),
    ("pd_multi_agg", "def pd_multi_agg(df: pd.DataFrame) -> pd.DataFrame:", "Groupby symbol agg mean price, sum volume.", "df=pd.DataFrame({'symbol':['A','A'],'price':[10,20],'volume':[1,2]}); out=pd_multi_agg(df); assert out.loc['A','volume']==3"),
]
# fmt: on

HR_PROBLEMS = [
    ("p01_cross_venue_arbitrage", "solve", "Cross-Venue Price Discrepancy",
     "Detect cross-venue arbitrage after fees. Input: quotes (time,symbol,venue,bid,ask). Output: rows where max_bid>min_ask across venues and edge_bps exceeds fee_bps+min_edge_bps."),
    ("p02_vwap", "solve", "VWAP From Tick Trades",
     "Per-symbol VWAP = sum(price*qty)/sum(qty)."),
    ("p03_resample_ohlcv", "solve", "Intraday OHLCV Bars",
     "Resample tick data (price,qty indexed by time) to OHLCV bars."),
    ("p04_pairs_zscore", "solve", "Pairs Spread Z-Score",
     "OLS hedge ratio on full sample; rolling z-score of spread with lookback."),
    ("p05_return_matrix", "solve", "Multi-Asset Return Matrix",
     "Long date,symbol,close → wide daily simple returns."),
    ("p06_rolling_beta", "solve", "Rolling Beta vs Benchmark",
     "Rolling cov(asset,bench)/var(bench)."),
    ("p07_fx_pnl", "solve", "FX-Consolidated PnL",
     "Convert local PnL to USD using daily FX rates; sum by date."),
    ("p08_twap_slippage", "solve", "TWAP Benchmark Slippage",
     "TWAP slippage in bps vs minute mids through execution time."),
    ("p09_basket_price", "solve", "Liquidity-Weighted Basket",
     "Weighted basket bid/ask from component quotes and weights."),
    ("p10_drop_stale", "solve", "Stale Quote Filter",
     "Drop quote rows where gap from previous quote for symbol exceeds threshold."),
    ("p11_momentum_decile", "solve", "Cross-Sectional Momentum Decile",
     "Assign decile 1-10 per date by return rank."),
    ("p12_calendar_spread", "solve", "Futures Calendar Spread",
     "Front minus next contract close by date."),
    ("p13_risk_parity", "solve", "Risk Parity Weights",
     "Weights proportional to 1/vol normalized to sum 1."),
    ("p14_adjust_prices", "solve", "Corporate Action Adjustments",
     "Apply adjustment factors to historical closes."),
    ("p15_book_imbalance", "solve", "Order Book Imbalance",
     "(bid_qty-ask_qty)/(bid_qty+ask_qty), zero depth → 0."),
    ("p16_signal_hit_rate", "solve", "Signal Hit Rate",
     "Fraction of signals where sign(fwd return) matches direction."),
    ("p17_sector_neutral_weights", "solve", "Sector-Neutral Weights",
     "Demean scores within sector; scale to unit gross leverage."),
    ("p18_realized_vol", "solve", "Realized Vol From Intraday Returns",
     "Annualized realized vol from minute returns."),
    ("p19_burst_detection", "solve", "Quote Burst Detection",
     "Flag symbol/windows with excessive quote updates."),
    ("p20_rolling_hedge", "solve", "Rolling Hedge Ratio",
     "Rolling cov(y,x)/var(x) on panel."),
]


def write_learning_package(name: str, problems: list, imports: str) -> None:
    base = ROOT / name / "learning"
    base.mkdir(parents=True, exist_ok=True)
    (base / "__init__.py").write_text("")

    stubs = [
        f'"""{name.upper()} learning drills — implement and run pytest."""\n',
        "from __future__ import annotations\n",
        imports,
        "\n",
    ]
    tests = [
        f'"""Tests for {name}/learning/problems.py"""\n',
        "import sys\n",
        "from pathlib import Path\n",
        "sys.path.insert(0, str(Path(__file__).resolve().parent))\n",
        "import numpy as np\n",
        "import pandas as pd\n",
        "import pytest\n",
        "from problems import *  # noqa: F403\n\n",
    ]

    for fname, sig, todo, assertion in problems:
        stubs.append(f"{sig}\n")
        stubs.append(f'    """TODO: {todo}"""\n')
        stubs.append("    raise NotImplementedError\n\n")

        tests.append(f"def test_{fname}():\n")
        tests.append(f"    {assertion}\n\n")

    (base / "problems.py").write_text("".join(stubs))
    (base / "test_learning.py").write_text("".join(tests))
    (base / "README.md").write_text(
        f"# {name.title()} Learning Drills\n\n"
        f"Implement functions in `problems.py` ({len(problems)} exercises).\n\n"
        f"```bash\ncd python\nsource .venv/bin/activate\npytest {name}/learning/test_learning.py -v\n```\n"
    )


def write_hackerrank_folders() -> None:
    src = ROOT / "scripts" / "hackerrank_source"
    hr_root = ROOT / "pandas" / "hackerrank"
    test_src = (src / "test_solutions.py").read_text()
    sol_src = (src / "solutions.py").read_text()
    prob_md = (src / "PROBLEMS.md").read_text()

    # Map old function names to folders
    fn_map = {
        "p01_cross_venue_arbitrage": ("solve_arbitrage_flags", "TestArbitrageFlags"),
        "p02_vwap": ("solve_vwap", "TestVwap"),
        "p03_resample_ohlcv": ("solve_resample_ohlcv", "TestResampleOhlcv"),
        "p04_pairs_zscore": ("solve_pairs_zscore", "TestPairsZscore"),
        "p05_return_matrix": ("solve_return_matrix", "TestReturnMatrix"),
        "p06_rolling_beta": ("solve_rolling_beta", "TestRollingBeta"),
        "p07_fx_pnl": ("solve_fx_pnl", "TestFxPnl"),
        "p08_twap_slippage": ("solve_twap_slippage", "TestTwapSlippage"),
        "p09_basket_price": ("solve_basket_price", "TestBasketPrice"),
        "p10_drop_stale": ("solve_drop_stale", "TestDropStale"),
        "p11_momentum_decile": ("solve_momentum_decile", "TestMomentumDecile"),
        "p12_calendar_spread": ("solve_calendar_spread", "TestCalendarSpread"),
        "p13_risk_parity": ("solve_risk_parity", "TestRiskParity"),
        "p14_adjust_prices": ("solve_adjust_prices", "TestAdjustPrices"),
        "p15_book_imbalance": ("solve_book_imbalance", "TestBookImbalance"),
        "p16_signal_hit_rate": ("solve_signal_hit_rate", "TestSignalHitRate"),
        "p17_sector_neutral_weights": ("solve_sector_neutral_weights", "TestSectorNeutralWeights"),
        "p18_realized_vol": ("solve_realized_vol", "TestRealizedVol"),
        "p19_burst_detection": ("solve_burst_detection", "TestBurstDetection"),
        "p20_rolling_hedge": ("solve_rolling_hedge", "TestRollingHedge"),
    }

    # Extract problem sections from PROBLEMS.md
    sections = prob_md.split("\n---\n")

    for i, (slug, entry_fn, title, summary) in enumerate(HR_PROBLEMS):
        folder = hr_root / slug
        folder.mkdir(parents=True, exist_ok=True)
        old_fn, test_class = fn_map[slug]
        section = sections[i + 1] if i + 1 < len(sections) else summary

        # Extract function stub from solutions.py
        start = sol_src.index(f"def {old_fn}")
        next_def = sol_src.find("\ndef ", start + 4)
        end = next_def if next_def != -1 else len(sol_src)
        stub_block = sol_src[start:end].replace(old_fn, "solve", 1)
        stub_block = stub_block.replace("PROBLEMS.md", "README.md")

        # Extract test class from monolithic test file
        cls_start = test_src.index(f"class {test_class}")
        next_class = test_src.find("\nclass Test", cls_start + 10)
        cls_end = next_class if next_class != -1 else len(test_src)
        class_body = test_src[cls_start:cls_end].strip()
        if "\n# ---" in class_body:
            class_body = class_body[: class_body.index("\n# ---")].strip()
        class_body = class_body.replace(old_fn, "solve")
        class_body = class_body.replace(f"class {test_class}", "class TestSolution")

        # First test method as sample for README
        sample = ""
        if "def test_" in class_body:
            m_start = class_body.index("def test_")
            m_end = class_body.find("\n\n", m_start)
            if m_end == -1:
                m_end = len(class_body)
            sample = class_body[m_start:m_end].strip()

        readme = f"""# {title}

{summary}

## Specification

{section.strip()}

## Sample test case

```python
{sample}
```

Full suite in `test_solution.py`.

## Implement

Edit `solution.py` and implement `solve()`.

## Run tests

```bash
cd python/pandas/hackerrank/{slug}
source ../../../.venv/bin/activate
pytest test_solution.py -v
```

Or:

```bash
./run.sh
```
"""
        (folder / "README.md").write_text(readme)

        solution = f'"""{title} — implement solve()."""\nfrom __future__ import annotations\n\nimport numpy as np\nimport pandas as pd\n\n\n' + stub_block + "\n"
        solution = solution.replace(f"def solve(", "def solve(")
        (folder / "solution.py").write_text(solution)

        # Extract test class from monolithic test file
        cls_start = test_src.index(f"class {test_class}")
        cls_end = test_src.index("\n\n# -", cls_start + 1) if f"\n\n# -" in test_src[cls_start:] else len(test_src)
        next_class = test_src.find("\nclass Test", cls_start + 10)
        if next_class != -1:
            cls_end = next_class
        class_body = test_src[cls_start:cls_end]
        class_body = class_body.replace(old_fn, "solve")
        class_body = class_body.replace(f"class {test_class}", "class TestSolution")

        test_body = class_body
        if "\n# ---" in test_body:
            test_body = test_body[: test_body.index("\n# ---")].strip()

        test_file = (
            '"""Auto-generated tests — do not edit unless fixing test bugs."""\n'
            "import numpy as np\nimport pandas as pd\nimport pytest\n"
            "from solution import solve\n\n" + test_body + "\n"
        )
        (folder / "test_solution.py").write_text(test_file)

        run_sh = f"""#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -f "../../../.venv/bin/activate" ]; then
  source "../../../.venv/bin/activate"
fi
pytest test_solution.py -v "$@"
"""
        (folder / "run.sh").write_text(run_sh)
        (folder / "run.sh").chmod(0o755)

    (hr_root / "README.md").write_text(
        "# HackerRank-Style Problems\n\n"
        "20 independent practice problems for fintech-style pandas workflows.\n\n"
        "| Folder | Topic |\n|--------|-------|\n"
        + "\n".join(f"| [{s}](./{s}/) | {t} |" for s, _, t, _ in HR_PROBLEMS)
        + "\n\nEach folder contains `README.md`, `solution.py`, `test_solution.py`, and `run.sh`.\n"
    )


def main() -> None:
    numpy_cs, pandas_cs = split_cheatsheet()
    (ROOT / "numpy").mkdir(exist_ok=True)
    (ROOT / "pandas").mkdir(exist_ok=True)
    (ROOT / "numpy" / "cheatsheet.md").write_text(numpy_cs)
    (ROOT / "pandas" / "cheatsheet.md").write_text(pandas_cs)

    write_learning_package("numpy", NUMPY_PROBLEMS, "import numpy as np\n")
    write_learning_package(
        "pandas",
        PANDAS_PROBLEMS,
        "import numpy as np\nimport pandas as pd\n",
    )

    write_hackerrank_folders()

    (ROOT / ".gitignore").write_text(".venv/\n__pycache__/\n*.pyc\n.pytest_cache/\n")

    (ROOT / "requirements.txt").write_text("numpy>=1.24\npandas>=2.0\npytest>=7.0\n")

    (ROOT / "pytest.ini").write_text(
        "[pytest]\naddopts = --import-mode=importlib\ntestpaths = numpy/learning pandas/learning\n"
    )

    (ROOT / "README.md").write_text(
        textwrap.dedent(
            """
            # Python Learning — NumPy & Pandas for Fintech

            A generic learning module for fintech work: cheatsheets, 104 drills, and 20 HackerRank-style practice problems.

            ## Setup (virtual environment)

            Create and use a venv at `python/.venv` (not committed):

            ```bash
            cd python
            python3 -m venv .venv
            source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
            pip install -U pip
            pip install -r requirements.txt
            ```

            Deactivate when done: `deactivate`

            ## Structure

            | Path | Contents |
            |------|----------|
            | [numpy/](./numpy/) | NumPy cheatsheet + 52 learning drills |
            | [pandas/](./pandas/) | Pandas cheatsheet + 52 learning drills + [hackerrank/](./pandas/hackerrank/) (20 problems) |
            | [basics.md](./basics.md) | General Python LeetCode refresher |

            ## Learning drills (TDD)

            ```bash
            source .venv/bin/activate
            pytest numpy/learning/test_learning.py -v
            pytest pandas/learning/test_learning.py -v
            ```

            Edit `problems.py` in each folder until tests pass.

            ## HackerRank-style problems

            Each problem lives in its own folder under `pandas/hackerrank/` with README, `solution.py`, tests, and `run.sh`.

            ```bash
            cd pandas/hackerrank/p02_vwap
            ../../.venv/bin/pytest test_solution.py -v
            # or
            ./run.sh
            ```

            ## Cheatsheets

            - [numpy/cheatsheet.md](./numpy/cheatsheet.md)
            - [pandas/cheatsheet.md](./pandas/cheatsheet.md)
            """
        ).strip()
        + "\n"
    )

    (ROOT / "numpy" / "README.md").write_text(
        "# NumPy\n\n- [cheatsheet.md](./cheatsheet.md)\n- [learning/](./learning/) — 52 drills\n"
    )
    (ROOT / "pandas" / "README.md").write_text(
        "# Pandas\n\n- [cheatsheet.md](./cheatsheet.md)\n- [learning/](./learning/) — 52 drills\n- [hackerrank/](./hackerrank/) — 20 full problems\n"
    )

    # Do not create numpy/__init__.py or pandas/__init__.py — avoids shadowing real libraries

    old = ROOT / "pandas-numpy"
    if old.exists():
        shutil.rmtree(old)

    print(f"Generated {len(NUMPY_PROBLEMS)} numpy + {len(PANDAS_PROBLEMS)} pandas learning problems")
    print(f"Generated {len(HR_PROBLEMS)} hackerrank folders")


if __name__ == "__main__":
    main()
