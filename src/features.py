import pandas as pd

def calculate_usage_decay(usage_df):
    """
    Pivots raw engagement data and calculates the decay metric.
    Usage Decay = Month 3 / (Month 1 + 1)
    """
  
    usage_pivot = usage_df.pivot(index='user_id', columns='month', values='login_count').reset_index()
    usage_pivot.columns = ['user_id', 'usage_m1', 'usage_m2', 'usage_m3']
    

    usage_pivot['usage_decay'] = usage_pivot['usage_m3'] / (usage_pivot['usage_m1'] + 1)
    
    return usage_pivot

def encode_contract(df):
    """Converts categorical contract into boolean."""
    df['is_monthly'] = (df['contract'] == 'Monthly').astype(int)
    return df