"""Data transformation tasks for the ETL pipeline."""
import pandas as pd
import numpy as np


def clean_dataframe(df):
    """Apply standard cleaning transformations."""
    df = df.drop_duplicates()
    df = df.dropna(subset=[col for col in df.columns if df[col].dtype == 'object'])
    for col in df.select_dtypes(include=[np.number]).columns:
        df[col] = df[col].fillna(df[col].median())
    return df


def normalize_columns(df, columns):
    """Min-max normalize specified numeric columns."""
    for col in columns:
        if col in df.columns:
            min_val = df[col].min()
            max_val = df[col].max()
            if max_val > min_val:
                df[col] = (df[col] - min_val) / (max_val - min_val)
    return df


def aggregate_metrics(df, group_by, metrics):
    """Aggregate metrics by specified grouping columns."""
    agg_dict = {}
    for metric, func in metrics.items():
        if metric in df.columns:
            agg_dict[metric] = func
    return df.groupby(group_by).agg(agg_dict).reset_index()
