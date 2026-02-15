import pandas as pd
import io

def load_data(file):
    """
    Loads data from a CSV or Excel file.
    """
    if file.name.endswith('.csv'):
        return pd.read_csv(file)
    elif file.name.endswith(('.xls', '.xlsx')):
        return pd.read_excel(file)
    else:
        raise ValueError("Unsupported file format. Please upload CSV or Excel.")

def convert_df_to_csv(df):
    """
    Converts a dataframe to CSV format for download.
    """
    return df.to_csv(index=False).encode('utf-8')

def format_currency(val):
    """
    Formats large numbers for better readability.
    """
    if pd.isna(val):
        return "N/A"
    if abs(val) >= 1_000_000_000:
        return f"${val/1_000_000_000:.2f}B"
    if abs(val) >= 1_000_000:
        return f"${val/1_000_000:.2f}M"
    return f"${val:,.2f}"
