import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import joblib

st.set_page_config(page_title="Churn Sentinel Dashboard", layout="wide")

@st.cache_resource
def load_assets():

    model = joblib.load('churn_predict_model.pkl')
    df = pd.read_csv('data/processed/churn_ready.csv')
    return model, df

try:
    model, df = load_assets()
except Exception as e:
    st.error(f"Error loading assets: {e}")
    st.stop()


st.sidebar.header("Risk Parameters")
decay_threshold = st.sidebar.slider("Usage Decay (Health Score)", 0.0, 1.0, 0.5)
min_fee = st.sidebar.number_input("Minimum Monthly Fee ($)", 0, 100, 20)


at_risk = df[(df['usage_decay'] <= decay_threshold) & (df['monthly_fee'] >= min_fee)]


st.title("Customer Churn Analysis Dashboard")
st.markdown("Behavioral monitoring to prevent customer loss.")


col1, col2, col3 = st.columns(3)
with col1:
    st.metric("At-Risk Customers", len(at_risk))
with col2:
    risk_revenue = at_risk['monthly_fee'].sum()
    st.metric("Revenue at Risk", f"${risk_revenue:,.2f}")
with col3:
    st.metric("Avg Decay Score", f"{at_risk['usage_decay'].mean():.2f}")

st.divider()


left_col, right_col = st.columns(2)

with left_col:
    st.subheader("The Engagement Cliff")
    fig, ax = plt.subplots()
    sns.kdeplot(data=df, x='usage_decay', hue='churned', fill=True, palette={0: "#3498db", 1: "#e74c3c"}, ax=ax)
   
    plt.axvline(decay_threshold, color='black', linestyle='--', label='Threshold')
    st.pyplot(fig)

with right_col:
    st.subheader("High Priority Watch List")
  
    watch_list = at_risk.sort_values(by='monthly_fee', ascending=False)
    st.dataframe(watch_list[['name', 'email', 'monthly_fee', 'usage_decay', 'tenure_months']])

csv = watch_list.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download Priority List for Sales Team",
    data=csv,
    file_name='priority_churn_list.csv',
    mime='text/csv',
)