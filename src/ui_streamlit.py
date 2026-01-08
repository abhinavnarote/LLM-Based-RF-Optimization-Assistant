
import streamlit as st
import pandas as pd
from src.preprocess1 import load_kpi_csv, basic_clean, add_simple_features
from src.kpi_analysis import rank_cells_by_metric, detect_anomalies, get_worst_cells
from src.llm_engine1 import build_prompt, call_openai


st.set_page_config(page_title='AI RF Optimization Assistant', layout='wide')

st.title('AI RF Optimization Assistant — Demo')
uploaded = st.file_uploader('Upload KPI CSV', type=['csv'])

if uploaded is None:
    st.info('No file uploaded. Using sample dataset included in repo.')
    df = load_kpi_csv('/Users/abhinav/Abhinav/MS/Profile/LLM-Based-RF-Optimization-Assistant/data')
else:
    df = load_kpi_csv(uploaded)

df = basic_clean(df)
df = add_simple_features(df)

st.sidebar.header('Analysis settings')
metric = st.sidebar.selectbox('Rank by metric', ['prb_util_pct','drop_rate_pct','dl_throughput_mbps','sinr_db'])
top_n = st.sidebar.slider('Top N cells', 5, 25, 10)

st.subheader('Dataset preview')
st.dataframe(df.sample(min(100, len(df))))

st.subheader('Top cells by metric (aggregated mean)')
top_cells = rank_cells_by_metric(df, metric=metric, top_n=top_n)
st.table(top_cells)

st.subheader('Anomaly detection (IsolationForest on aggregated features)')
anomalies = detect_anomalies(df)
st.table(anomalies.head(15))

st.subheader('Ask the LLM for recommendations (requires OPENAI_API_KEY in environment)')
if st.button('Generate LLM Recommendations'):
    agg = anomalies.reset_index().head(15).to_csv(index=False)
    prompt = build_prompt(agg, context_notes='Use telecom engineering best practices.')
    try:
        answer = call_openai(prompt)
        st.text_area('LLM Response (raw)', value=answer, height=300)
    except Exception as e:
        st.error('LLM call failed: ' + str(e))
