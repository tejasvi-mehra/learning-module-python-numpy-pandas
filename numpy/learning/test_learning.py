"""Tests for numpy/learning/problems.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import pandas as pd
import pytest
from problems import *  # noqa: F403

def test_np_zeros_2d():
    assert np_zeros_2d(2, 3).shape == (2, 3) and np_zeros_2d(2,3).sum()==0

def test_np_ones_1d():
    np.testing.assert_array_equal(np_ones_1d(4), np.ones(4))

def test_np_arange_end():
    np.testing.assert_array_equal(np_arange_end(0,10,2), np.array([0,2,4,6,8]))

def test_np_linspace_inclusive():
    assert np_linspace_inclusive(0,1,5)[-1] == 1.0 and len(np_linspace_inclusive(0,1,5))==5

def test_np_reshape_2d():
    np.testing.assert_array_equal(np_reshape_2d(np.arange(6),2,3), np.arange(6).reshape(2,3))

def test_np_flatten():
    np.testing.assert_array_equal(np_flatten(np.array([[1,2],[3,4]])), np.array([1,2,3,4]))

def test_np_get_column():
    np.testing.assert_array_equal(np_get_column(np.array([[1,2],[3,4]]), 1), np.array([2,4]))

def test_np_mask_positive():
    np.testing.assert_array_equal(np_mask_positive(np.array([-1,0,2,3])), np.array([2,3]))

def test_np_where_nonneg():
    np.testing.assert_array_equal(np_where_nonneg(np.array([-1.,2.])), np.array([0.,2.]))

def test_np_sum_axis0():
    assert np_sum_axis0(np.array([[1,2],[3,4]])).tolist() == [4,6]

def test_np_mean_axis1():
    assert np_mean_axis1(np.array([[1,3],[2,4]])).tolist() == [2.,3.]

def test_np_std_sample():
    assert np_std_sample(np.array([2.,4.,4.,4.,5.,5.,7.,9.])) == pytest.approx(2.0)

def test_np_cumsum_1d():
    np.testing.assert_array_equal(np_cumsum_1d(np.array([1,2,3])), np.array([1,3,6]))

def test_np_cumprod_1d():
    np.testing.assert_array_equal(np_cumprod_1d(np.array([1,2,3])), np.array([1,2,6]))

def test_np_argmax_index():
    assert np_argmax_index(np.array([3,1,4,1])) == 2

def test_np_argmin_index():
    assert np_argmin_index(np.array([3,1,4,1])) == 1

def test_np_clip_range():
    np.testing.assert_array_equal(np_clip_range(np.array([-1,5,2]),0,4), np.array([0,4,2]))

def test_np_add_row_vector():
    np.testing.assert_array_equal(np_add_row_vector(np.ones((2,3)), np.array([1,2,3])), np.array([[2,3,4],[2,3,4]]))

def test_np_dot_1d():
    assert np_dot_1d(np.array([1.,2.]), np.array([3.,4.])) == 11.0

def test_np_matmul_2d():
    np.testing.assert_array_equal(np_matmul_2d(np.array([[1,2]]), np.array([[3],[4]])), np.array([[11]]))

def test_np_outer():
    np.testing.assert_array_equal(np_outer(np.array([1,2]), np.array([3,4])), np.array([[3,4],[6,8]]))

def test_np_column_stack_pair():
    np.testing.assert_array_equal(np_column_stack_pair(np.array([1,2]), np.array([3,4])), np.array([[1,3],[2,4]]))

def test_np_vstack_arrays():
    assert np_vstack_arrays(np.array([[1]]), np.array([[2]])).shape == (2,1)

def test_np_hstack_arrays():
    assert np_hstack_arrays(np.array([[1],[2]]), np.array([[3],[4]])).tolist() == [[1,3],[2,4]]

def test_np_concat_axis1():
    assert np_concat_axis1(np.zeros((2,1)), np.ones((2,2))).shape == (2,3)

def test_np_tile_row():
    assert np_tile_row(np.array([1,2]), 3).shape == (3,2)

def test_np_repeat_each():
    np.testing.assert_array_equal(np_repeat_each(np.array([1,2]), 2), np.array([1,1,2,2]))

def test_np_unique_sorted():
    np.testing.assert_array_equal(np_unique_sorted(np.array([3,1,2,1])), np.array([1,2,3]))

def test_np_unique_counts():
    assert np_unique_counts(np.array([1,1,2])) == {1:2, 2:1}

def test_np_sort_desc():
    np.testing.assert_array_equal(np_sort_desc(np.array([3,1,2])), np.array([3,2,1]))

def test_np_argsort_asc():
    np.testing.assert_array_equal(np_argsort_asc(np.array([3,1,2])), np.array([1,2,0]))

def test_np_median():
    assert np_median(np.array([1.,3.,2.])) == 2.0

def test_np_nanmean_1d():
    assert np_nanmean_1d(np.array([1., np.nan, 3.])) == 2.0

def test_np_nansum_1d():
    assert np_nansum_1d(np.array([1., np.nan, 3.])) == 4.0

def test_np_count_nan():
    assert np_count_nan(np.array([1., np.nan, np.nan])) == 2

def test_np_nan_to_zero():
    np.testing.assert_array_equal(np_nan_to_zero(np.array([1., np.nan])), np.array([1.,0.]))

def test_np_pearson_corr():
    assert np_pearson_corr(np.array([1,2,3]), np.array([2,4,6])) == pytest.approx(1.0)

def test_np_sample_cov():
    assert np_sample_cov(np.array([1.,2.,3.]), np.array([2.,4.,6.])) == pytest.approx(2.0)

def test_np_diff_1d():
    np.testing.assert_array_equal(np_diff_1d(np.array([1,4,9])), np.array([3,5]))

def test_np_log_returns():
    r = np_log_returns(np.array([100.,110.])); assert len(r)==1 and r[0]==pytest.approx(np.log(1.1))

def test_np_simple_returns():
    assert np_simple_returns(np.array([100.,110.]))[0] == pytest.approx(0.1)

def test_np_l2_norm():
    assert np_l2_norm(np.array([3.,4.])) == 5.0

def test_np_solve_linear():
    np.testing.assert_allclose(np_solve_linear(np.array([[2.,0.],[0.,3.]]), np.array([4.,6.])), np.array([2.,2.]))

def test_np_weighted_average():
    assert np_weighted_average(np.array([10.,20.]), np.array([1.,3.])) == 17.5

def test_np_normalize_weights():
    np.testing.assert_allclose(np_normalize_weights(np.array([1.,3.])), np.array([0.25,0.75]))

def test_np_demean():
    assert np_demean(np.array([1.,2.,3.])).sum() == pytest.approx(0)

def test_np_row_demean_matrix():
    r = np_row_demean_matrix(np.array([[1,3],[5,7]])); assert r[0].sum()==0 and r[1].sum()==0

def test_np_pairwise_euclidean():
    assert np_pairwise_euclidean(np.array([0.,0.]), np.array([3.,4.])) == 5.0

def test_np_meshgrid_coords():
    X,Y=np_meshgrid_coords(np.array([0,1]), np.array([10,20])); assert X.shape==(2,2) and X[0,0]==0 and Y[0,0]==10

def test_np_digitize_bins():
    np.testing.assert_array_equal(np_digitize_bins(np.array([1.5,3.0]), np.array([1,2,3])), np.array([2,3]))

def test_np_select_piecewise():
    np.testing.assert_array_equal(np_select_piecewise(np.array([-1,0,2])), np.array([-1,0,1]))

def test_np_ewma():
    out=np_ewma(np.array([1.,2.,3.]), 0.5); assert out[1]==pytest.approx(1.5)

