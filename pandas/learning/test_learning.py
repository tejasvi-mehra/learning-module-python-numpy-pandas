"""Tests for pandas/learning/problems.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import pandas as pd
import pytest
from problems import *  # noqa: F403

def test_pd_filter_volume():
    df=pd.DataFrame({'symbol':['A','B'],'volume':[100,50]}); assert len(pd_filter_volume(df,75))==1

def test_pd_select_cols():
    df=pd.DataFrame({'a':[1],'b':[2],'c':[3]}); assert list(pd_select_cols(df,['a','c']).columns)==['a','c']

def test_pd_loc_symbol():
    df=pd.DataFrame({'symbol':['A','B'],'x':[1,2]}); assert len(pd_loc_symbol(df,'A'))==1

def test_pd_iloc_first_n():
    df=pd.DataFrame({'x':[1,2,3]}); assert len(pd_iloc_first_n(df,2))==2

def test_pd_query_price():
    df=pd.DataFrame({'price':[10,20]}); assert len(pd_query_price(df,15))==1

def test_pd_assign_mid():
    df=pd.DataFrame({'bid':[99],'ask':[101]}); assert pd_assign_mid(df)['mid'].iloc[0]==100

def test_pd_sort_by_volume():
    df=pd.DataFrame({'volume':[1,3,2]}); assert pd_sort_by_volume(df).iloc[0]['volume']==3

def test_pd_drop_dup_symbol():
    df=pd.DataFrame({'symbol':['A','A','B'],'x':[1,2,3]}); assert len(pd_drop_dup_symbol(df))==2

def test_pd_rename_col():
    df=pd.DataFrame({'old':[1]}); assert 'new' in pd_rename_col(df,{'old':'new'}).columns

def test_pd_set_date_index():
    df=pd.DataFrame({'date':['2024-01-02','2024-01-01'],'x':[1,2]}); assert pd_set_date_index(df,'date').index[0]==pd.Timestamp('2024-01-01')

def test_pd_merge_inner_date():
    l=pd.DataFrame({'date':['d1'],'a':[1]}); r=pd.DataFrame({'date':['d1'],'b':[2]}); assert 'b' in pd_merge_inner_date(l,r).columns

def test_pd_merge_left_symbol():
    t=pd.DataFrame({'symbol':['A','B'],'q':[1,2]}); r=pd.DataFrame({'symbol':['A'],'name':['aa']}); assert pd.isna(pd_merge_left_symbol(t,r).iloc[1]['name'])

def test_pd_concat_rows():
    assert len(pd_concat_rows(pd.DataFrame({'x':[1]}), pd.DataFrame({'x':[2]})))==2

def test_pd_concat_cols():
    a=pd.DataFrame({'x':[1]}); b=pd.DataFrame({'y':[2]}); assert set(pd_concat_cols(a,b).columns)=={'x','y'}

def test_pd_pivot_close():
    df=pd.DataFrame({'date':['d1','d1'],'symbol':['A','B'],'close':[1,2]}); assert pd_pivot_close(df).loc['d1','A']==1

def test_pd_melt_prices():
    w=pd.DataFrame({'A':[1],'B':[2]}, index=['d1']); out=pd_melt_prices(w.reset_index().rename(columns={'index':'date'})); assert 'symbol' in out.columns

def test_pd_group_sum_volume():
    df=pd.DataFrame({'symbol':['A','A'],'volume':[10,20]}); assert pd_group_sum_volume(df)['A']==30

def test_pd_group_mean_price():
    df=pd.DataFrame({'symbol':['A','A'],'price':[10,20]}); assert pd_group_mean_price(df)['A']==15

def test_pd_group_demean_ret():
    df=pd.DataFrame({'date':['d1','d1'],'ret':[0.1,0.3]}); assert pd_group_demean_ret(df)['ret_dm'].sum()==pytest.approx(0)

def test_pd_group_filter_liquid():
    df=pd.DataFrame({'symbol':['A','A','B'],'volume':[100,100,10]}); assert set(pd_group_filter_liquid(df,150)['symbol'])=={'A'}

def test_pd_group_nunique_dates():
    df=pd.DataFrame({'symbol':['A','A','B'],'date':['d1','d2','d1']}); assert pd_group_nunique_dates(df)['A']==2

def test_pd_ffill_close():
    df=pd.DataFrame({'date':pd.to_datetime(['2024-01-01','2024-01-02']),'symbol':['A','A'],'close':[1.,np.nan]}); assert pd_ffill_close(df)['close'].iloc[1]==1

def test_pd_bfill_close():
    df=pd.DataFrame({'date':pd.to_datetime(['2024-01-01','2024-01-02']),'symbol':['A','A'],'close':[np.nan,2.]}); assert pd_bfill_close(df)['close'].iloc[0]==2

def test_pd_fillna_zero():
    df=pd.DataFrame({'x':[1.,np.nan]}); assert pd_fillna_zero(df,'x')['x'].iloc[1]==0

def test_pd_dropna_price():
    df=pd.DataFrame({'price':[1.,np.nan]}); assert len(pd_dropna_price(df))==1

def test_pd_pct_change_close():
    df=pd.DataFrame({'symbol':['A','A'],'close':[100,110]}); assert pd_pct_change_close(df)['ret'].iloc[1]==pytest.approx(0.1)

def test_pd_shift_close():
    df=pd.DataFrame({'symbol':['A','A'],'close':[1,2]}); assert pd_shift_close(df,1)['prev_close'].iloc[1]==1

def test_pd_diff_close():
    df=pd.DataFrame({'symbol':['A','A'],'close':[10,13]}); assert pd_diff_close(df)['chg'].iloc[1]==3

def test_pd_rolling_mean_3():
    s=pd.Series([1.,2.,3.,4.]); assert pd_rolling_mean_3(s).iloc[2]==2

def test_pd_rolling_std_5():
    s=pd.Series([1.,2.,3.,4.,5.]); assert pd_rolling_std_5(s).iloc[4]==pytest.approx(s.std(ddof=1))

def test_pd_ewm_mean_span():
    s=pd.Series([1.,2.,3.]); assert len(pd_ewm_mean_span(s,2))==3

def test_pd_expanding_sum():
    s=pd.Series([1,2,3]); assert pd_expanding_sum(s).iloc[-1]==6

def test_pd_resample_daily_sum():
    s=pd.Series([1,2], index=pd.date_range('2024-01-01', periods=2, freq='h')); assert pd_resample_daily_sum(s).iloc[0]==3

def test_pd_resample_daily_last():
    s=pd.Series([1,2], index=pd.date_range('2024-01-01', periods=2, freq='h')); assert pd_resample_daily_last(s).iloc[0]==2

def test_pd_merge_asof_trade():
    tr=pd.DataFrame({'time':pd.to_datetime(['2024-01-01 10:00:30']),'symbol':['A'],'qty':[1]}); qu=pd.DataFrame({'time':pd.to_datetime(['2024-01-01 10:00:00']),'symbol':['A'],'bid':[9],'ask':[10]}); assert pd_merge_asof_trade(tr,qu)['bid'].iloc[0]==9

def test_pd_rank_ret_by_date():
    df=pd.DataFrame({'date':['d1','d1'],'ret':[0.1,0.3]}); assert pd_rank_ret_by_date(df).loc[df['ret']==0.3,'rank'].iloc[0]==2

def test_pd_nlargest_volume():
    df=pd.DataFrame({'volume':[1,3,2]}); assert pd_nlargest_volume(df,1)['volume'].iloc[0]==3

def test_pd_nsmallest_spread():
    df=pd.DataFrame({'spread':[0.5,0.1,0.3]}); assert pd_nsmallest_spread(df,1)['spread'].iloc[0]==0.1

def test_pd_value_counts_symbol():
    df=pd.DataFrame({'symbol':['A','A','B']}); assert pd_value_counts_symbol(df)['A']==2

def test_pd_crosstab_sector_side():
    df=pd.DataFrame({'sector':['T','T','E'],'side':['B','S','B']}); assert pd_crosstab_sector_side(df).shape[0]>=1

def test_pd_cut_vol_bins():
    s=pd.Series([1,2,3,4,5,6,7,8,9,10]); assert len(pd_cut_vol_bins(s,5).dropna())==10

def test_pd_qcut_retiles():
    s=pd.Series(range(10)); assert pd_qcut_retiles(s,5).nunique()==5

def test_pd_str_upper_symbol():
    df=pd.DataFrame({'symbol':['aapl']}); assert pd_str_upper_symbol(df)['symbol'].iloc[0]=='AAPL'

def test_pd_str_contains_venue():
    df=pd.DataFrame({'venue':['XNYS','ARCX']}); assert len(pd_str_contains_venue(df,'NYSE'))==1

def test_pd_to_datetime_col():
    df=pd.DataFrame({'d':['2024-01-01']}); assert pd.api.types.is_datetime64_any_dtype(pd_to_datetime_col(df,'d')['d'])

def test_pd_to_numeric_coerce():
    s=pd.Series(['1','x','3']); assert pd.isna(pd_to_numeric_coerce(s).iloc[1])

def test_pdastype_category():
    df=pd.DataFrame({'symbol':['A','B']}); assert pdastype_category(df,'symbol')['symbol'].dtype.name=='category'

def test_pd_stack_unstack():
    w=pd.DataFrame({'A':[1],'B':[2]}, index=['d1']); assert len(pd_stack_unstack(w))==2

def test_pd_corr_returns():
    w=pd.DataFrame({'A':[0.1,-0.1],'B':[0.1,-0.1]}); assert pd_corr_returns(w).loc['A','B']==pytest.approx(1)

def test_pd_cov_returns():
    w=pd.DataFrame({'A':[1.,2.],'B':[1.,2.]}); assert pd_cov_returns(w).loc['A','B']==pytest.approx(0.5)

def test_pd_between_filter():
    df=pd.DataFrame({'x':[1,5,9]}); assert len(pd_between_filter(df,'x',4,8))==1

def test_pd_multi_agg():
    df=pd.DataFrame({'symbol':['A','A'],'price':[10,20],'volume':[1,2]}); out=pd_multi_agg(df); assert out.loc['A','volume']==3

