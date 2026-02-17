import streamlit as st
import pandas as pd
import joblib 

model = joblib.load('notebooks/churn_predict_model.pkl')
df = pd.read_csv('data/processed/churn_ready.csv')

st.title("Customer Churn Dashboard")

threshold = st.sidebar.slider("Usage Decay Threshold", 0.0, 1.0, 0.5)

risks = df[df['usage_decay'] < threshold]

st.metric("Customers at Risk", len(risks))
st.write(risks[['name', 'email', 'usage_decay', 'monthly_fee']])