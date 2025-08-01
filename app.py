import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(page_title="Cloud Usage Monitor", layout="wide")

# App title
st.title("📊 Cloud Resource Usage Monitoring Tool - Group 8")

# File uploader
uploaded_file = st.file_uploader("Upload Usage CSV File", type=["csv"])

# Load data
if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    # Default sample path (adjust as needed)
    df = pd.read_csv("usage_sample.csv")

# Convert 'Date' to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Sidebar filters
st.sidebar.header("Filter")
selected_service = st.sidebar.multiselect(
    "Select Services",
    options=df['Service'].unique(),
    default=df['Service'].unique()
)

# Apply filters
filtered_df = df[df['Service'].isin(selected_service)]

# Summary section
st.subheader("📌 Usage Summary")
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Usage Hours", filtered_df['UsageHours'].sum())
with col2:
    st.metric("Total Cost ($)", round(filtered_df['Cost'].sum(), 2))

# Line chart: Cost over Time
fig1 = px.line(
    filtered_df,
    x='Date',
    y='Cost',
    color='Service',
    markers=True,
    title="💰 Cost Over Time"
)
st.plotly_chart(fig1, use_container_width=True)

# Bar chart: Usage Hours Over Time
fig2 = px.bar(
    filtered_df,
    x='Date',
    y='UsageHours',
    color='Service',
    barmode="group",
    title="🕒 Usage Hours Over Time"
)
st.plotly_chart(fig2, use_container_width=True)

# Raw Data
with st.expander("📄 View Raw Data"):
    st.dataframe(filtered_df)
