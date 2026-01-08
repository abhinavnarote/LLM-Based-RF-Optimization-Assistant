
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

def rank_cells_by_metric(df, metric='prb_util_pct', top_n=10):
    agg = df.groupby('cell_id')[metric].mean().reset_index().sort_values(by=metric, ascending=False)
    return agg.head(top_n)

def detect_anomalies(df, features=None, contamination=0.05):
    # Simple IsolationForest on aggregated features per cell
    if features is None:
        features = ['rsrp_dbm','rsrq_db','sinr_db','dl_throughput_mbps','prb_util_pct','ho_success_pct','drop_rate_pct']
    agg = df.groupby('cell_id')[features].mean()
    iso = IsolationForest(contamination=contamination, random_state=42)
    iso.fit(agg.fillna(0))
    preds = iso.predict(agg.fillna(0))
    agg['anomaly_score'] = iso.decision_function(agg.fillna(0))
    agg['anomaly'] = (preds == -1).astype(int)
    return agg.reset_index().sort_values(by='anomaly', ascending=False)

def get_worst_cells(df, metric='drop_rate_pct', n=10):
    return rank_cells_by_metric(df, metric=metric, top_n=n)

if __name__ == '__main__':
    import sys
    DEFAULT_PATH = "/Users/abhinav/Abhinav/MS/Profile/LLM-Based-RF-Optimization-Assistant/data/sample_kpis.csv"

# Only use sys.argv if running from TERMINAL (not Jupyter)
#if len(sys.argv) > 1 and sys.argv[1].endswith(".csv"):
   # path = sys.argv[1]
#else:
    #path = DEFAULT_PATH

   
    path = "/Users/abhinav/Abhinav/MS/Profile/LLM-Based-RF-Optimization-Assistant/data/sample_kpis.csv"
    # Load the file
    df = pd.read_csv(path, parse_dates=['timestamp'])
    print('Top 10 cells by PRB utilization:')
    print(rank_cells_by_metric(df, 'prb_util_pct', 10).to_string(index=False))
    print('\nAnomaly detection (cells marked 1 are anomalies):')
    print(detect_anomalies(df).head(15).to_string(index=False))
