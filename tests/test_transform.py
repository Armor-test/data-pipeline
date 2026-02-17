"""Tests for ETL transform functions."""
import pandas as pd
import numpy as np
from etl.transform import clean_dataframe, normalize_columns, aggregate_metrics


def test_clean_dataframe_removes_duplicates():
    df = pd.DataFrame({'a': [1, 1, 2], 'b': ['x', 'x', 'y']})
    result = clean_dataframe(df)
    assert len(result) == 2


def test_clean_dataframe_fills_numeric_na():
    df = pd.DataFrame({'a': [1.0, np.nan, 3.0], 'b': ['x', 'y', 'z']})
    result = clean_dataframe(df)
    assert result['a'].isna().sum() == 0


def test_normalize_columns():
    df = pd.DataFrame({'value': [0, 50, 100]})
    result = normalize_columns(df, ['value'])
    assert result['value'].tolist() == [0.0, 0.5, 1.0]


def test_aggregate_metrics():
    df = pd.DataFrame({
        'group': ['a', 'a', 'b'],
        'count': [10, 20, 30],
    })
    result = aggregate_metrics(df, ['group'], {'count': 'sum'})
    assert len(result) == 2
