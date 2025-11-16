import streamlit as st
import pandas as pd
import plotly.express as px
import json

st.title("AI Platform for Tax and Customs Evasion Prevention - Egypt")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/processed_invoices.csv')
    report = json.load(open('data/evasion_report.json', 'r'))
    return df, report

df, report = load_data()

# Visualization
fig = px.scatter(df, x='amount', y='risk_score', color='anomaly',
                 title="Transaction Amounts vs. Risk Scores (Anomalies Highlighted)")
st.plotly_chart(fig)

st.subheader("Evasion Alerts Report")
st.json(report)

st.subheader("High-Risk Summary")
if report['high_risk_count'] > 0:
    st.warning(f"{report['high_risk_count']} potential evasion cases detected!")
else:
    st.success("No high-risk cases.")