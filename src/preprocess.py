
import pandas as pd

def load_kpi_csv(path):
    """Load KPI CSV and basic parsing."""
    df = pd.read_csv(path, parse_dates=['timestamp'])
    return df

def basic_clean(df):
    # Drop duplicates, fill na, ensure types
    df = df.drop_duplicates()
    numeric_cols = ['rsrp_dbm','rsrq_db','sinr_db','cqi','dl_throughput_mbps','prb_util_pct','ho_success_pct','drop_rate_pct']
    for c in numeric_cols:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    df = df.dropna(subset=numeric_cols)
    return df

def add_simple_features(df):
    # Example feature: cell load category
    df = df.copy()
    df['high_prb'] = (df['prb_util_pct'] > 85).astype(int)
    df['low_sinr'] = (df['sinr_db'] < 3).astype(int)
    return df

if __name__ == '__main__':
    import sys
    path = sys.argv[1] if len(sys.argv)>1 else '../data/sample_kpis.csv'
    df = load_kpi_csv(path)
    df = basic_clean(df)
    df = add_simple_features(df)
    print(df.head().to_string(index=False))
