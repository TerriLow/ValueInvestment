import pandas as pd
import numpy as np

def calculate_metrics(df):
    """
    Calculates various value investing metrics from raw financial data.
    Assumes standard column names are present.
    """
    # Defensive copies
    df = df.copy()
    
    # Example calculations (names should match common exports or be cleaned)
    # Price to Earnings (P/E)
    if 'Market Cap' in df.columns and 'Net Income' in df.columns:
        df['P/E Ratio'] = df['Market Cap'] / df['Net Income']
        
    # Price to Book (P/B)
    if 'Market Cap' in df.columns and 'Total Shareholders Equity' in df.columns:
        df['P/B Ratio'] = df['Market Cap'] / df['Total Shareholders Equity']
        
    # Debt to Equity (D/E)
    if 'Total Liabilities' in df.columns and 'Total Shareholders Equity' in df.columns:
        df['Debt to Equity'] = df['Total Liabilities'] / df['Total Shareholders Equity']
        
    # Return on Equity (ROE)
    if 'Net Income' in df.columns and 'Total Shareholders Equity' in df.columns:
        df['ROE %'] = (df['Net Income'] / df['Total Shareholders Equity']) * 100
        
    # Dividend Yield
    if 'Dividends Paid' in df.columns and 'Market Cap' in df.columns:
        df['Dividend Yield %'] = (abs(df['Dividends Paid']) / df['Market Cap']) * 100

    return df

def apply_filters(df, filters):
    """
    Applies filters to the dataframe based on user criteria.
    filters: dict of {column_name: (min_val, max_val)}
    """
    filtered_df = df.copy()
    for col, bounds in filters.items():
        if col in filtered_df.columns:
            min_val, max_val = bounds
            filtered_df = filtered_df[(filtered_df[col] >= min_val) & (filtered_df[col] <= max_val)]
    return filtered_df
