#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import sys
import os
from pathlib import Path

# --- 1. CONFIGURATION ---
# The exact folder path you provided
BASE_DIR = Path('/Users/abhinav/Abhinav/MS/Profile/LLM-Based-RF-Optimization-Assistant/data')
# The expected filename (Change this if your file is named differently)
FILENAME = 'sample_kpis.csv' 

def load_kpi_csv(path):
    """Load KPI CSV and basic parsing."""
    try:
        df = pd.read_csv(path, parse_dates=['timestamp'])
        return df
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return pd.DataFrame()

def basic_clean(df):
    """Drop duplicates, fill na, ensure types."""
    if df.empty:
        return df

    df = df.drop_duplicates()
    
    # Expected numeric columns
    target_cols = ['rsrp_dbm','rsrq_db','sinr_db','cqi','dl_throughput_mbps','prb_util_pct','ho_success_pct','drop_rate_pct']
    
    # Process only columns that exist
    present_cols = [c for c in target_cols if c in df.columns]
    for c in present_cols:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    
    if present_cols:
        df = df.dropna(subset=present_cols)
    return df

def add_simple_features(df):
    """Add engineering features."""
    if df.empty:
        return df
    df = df.copy()
    if 'prb_util_pct' in df.columns:
        df['high_prb'] = (df['prb_util_pct'] > 85).astype(int)
    if 'sinr_db' in df.columns:
        df['low_sinr'] = (df['sinr_db'] < 3).astype(int)
    return df

if __name__ == '__main__':
    # Construct the full path
    full_path = BASE_DIR / FILENAME
    
    print(f"📂 Target path: {full_path}")

    # 1. Check if the specific file exists
    if full_path.exists():
        print("✅ File found. Loading data...")
        df = load_kpi_csv(full_path)
        
        # Process
        df = basic_clean(df)
        df = add_simple_features(df)
        
        print(f"\n✅ Data Loaded Successfully. Rows: {len(df)}")
        print(df.head().to_string(index=False))

    # 2. If file not found, help the user debug by listing what IS in that folder
    else:
        print(f"❌ File not found: {FILENAME}")
        
        if BASE_DIR.exists():
            print(f"\nbut the folder exists! Here are the files inside '{BASE_DIR.name}':")
            files = list(BASE_DIR.glob('*'))
            if files:
                for f in files:
                    print(f" - {f.name}")
            else:
                print(" - (The folder is empty)")
        else:
            print(f"\n❌ The folder itself does not exist: {BASE_DIR}")
            print("Please check the path spelling.")



# In[ ]:




