import os

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine

# --------------------------------------------------
# Database Connection
# --------------------------------------------------

load_dotenv()

DATABASE_URL = (
    f"postgresql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

engine = create_engine(DATABASE_URL)

# --------------------------------------------------
# Streamlit Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="PaymentPulse",
    page_icon="💳",
    layout="wide"
)

st.title("💳 PaymentPulse")
st.caption("UPI Product Analytics Dashboard")

# --------------------------------------------------
# Load Data
# --------------------------------------------------

@st.cache_data
def load_data():
    query = """
    SELECT *
    FROM transactions
    """

    df = pd.read_sql(query, engine)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    return df


df = load_data()

# --------------------------------------------------
# Sidebar Filters
# --------------------------------------------------

st.sidebar.header("Filters")

selected_bank = st.sidebar.multiselect(
    "Bank",
    sorted(df["bank"].unique()),
    default=sorted(df["bank"].unique())
)

selected_city = st.sidebar.multiselect(
    "City",
    sorted(df["city"].unique()),
    default=sorted(df["city"].unique())
)

selected_device = st.sidebar.multiselect(
    "Device",
    sorted(df["device_type"].unique()),
    default=sorted(df["device_type"].unique())
)

filtered_df = df[
    (df["bank"].isin(selected_bank))
    &
    (df["city"].isin(selected_city))
    &
    (df["device_type"].isin(selected_device))
].copy()

filtered_df["hour"] = filtered_df["timestamp"].dt.hour
filtered_df["date"] = filtered_df["timestamp"].dt.date

# --------------------------------------------------
# KPI Cards
# --------------------------------------------------

success_rate = (
    (filtered_df["payment_status"] == "Success").mean() * 100
)

failure_rate = (
    (filtered_df["payment_status"] == "Failed").mean() * 100
)

avg_duration = filtered_df["payment_duration_sec"].mean()

payment_volume = filtered_df["amount"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Success Rate", f"{success_rate:.2f}%")
c2.metric("Failure Rate", f"{failure_rate:.2f}%")
c3.metric("Avg Duration", f"{avg_duration:.2f} sec")
c4.metric("Payment Volume", f"₹{payment_volume:,.0f}")

st.divider()

# --------------------------------------------------
# Daily Success Trend
# --------------------------------------------------

daily_success = (
    filtered_df
    .groupby("date")["payment_status"]
    .apply(lambda x: (x == "Success").mean() * 100)
    .reset_index(name="success_rate")
)

fig = px.line(
    daily_success,
    x="date",
    y="success_rate",
    markers=True,
    title="Daily Payment Success Rate"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Success Rate by Bank
# --------------------------------------------------

bank_df = (
    filtered_df
    .groupby("bank")["payment_status"]
    .apply(lambda x: (x == "Success").mean() * 100)
    .reset_index(name="success_rate")
)

fig = px.bar(
    bank_df,
    x="bank",
    y="success_rate",
    color="success_rate",
    title="Success Rate by Bank"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Merchant Category Success Rate
# --------------------------------------------------

merchant_df = (
    filtered_df
    .groupby("merchant_category")["payment_status"]
    .apply(lambda x: (x == "Success").mean() * 100)
    .reset_index(name="success_rate")
)

fig = px.bar(
    merchant_df,
    x="merchant_category",
    y="success_rate",
    color="success_rate",
    title="Merchant Category Success Rate"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Failure Reason Distribution
# --------------------------------------------------

failure_df = (
    filtered_df[
        filtered_df["payment_status"] == "Failed"
    ]
    .groupby("failure_reason")
    .size()
    .reset_index(name="count")
)

if not failure_df.empty:

    fig = px.pie(
        failure_df,
        names="failure_reason",
        values="count",
        title="Failure Reason Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Transactions by Hour
# --------------------------------------------------

hour_df = (
    filtered_df
    .groupby("hour")
    .size()
    .reset_index(name="transactions")
)

fig = px.bar(
    hour_df,
    x="hour",
    y="transactions",
    title="Transactions by Hour"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Transaction Amount Distribution
# --------------------------------------------------

fig = px.histogram(
    filtered_df,
    x="amount",
    nbins=40,
    title="Transaction Amount Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Product Recommendations
# --------------------------------------------------

st.header("📌 Product Recommendations")

top_failure = (
    filtered_df[
        filtered_df["payment_status"] == "Failed"
    ]["failure_reason"]
    .value_counts()
)

if not top_failure.empty:

    st.info(
        f"""
**Top Failure Reason:** {top_failure.index[0]}

Recommendation:
- Implement Smart Retry for timeout-related failures.
- Display a Bank Health indicator when failures spike.
- Improve retry messaging for users experiencing payment failures.
"""
    )

if failure_rate > 2:

    st.warning(
        f"""
Current failure rate is **{failure_rate:.2f}%**, which is above the target.

Suggested Actions:

- Investigate partner bank outages.
- Monitor peak-hour traffic.
- Optimize payment timeout thresholds.
"""
    )

worst_bank = (
    filtered_df
    .groupby("bank")["payment_status"]
    .apply(lambda x: (x == "Success").mean() * 100)
    .sort_values()
)

if not worst_bank.empty:

    st.success(
        f"""
Lowest Performing Bank:
**{worst_bank.index[0]}**
({worst_bank.iloc[0]:.2f}% success rate)

Recommendation:
Prioritize engineering investigation for this partner bank and monitor its payment health in real time.
"""
    )

st.divider()

st.caption("Built with PostgreSQL • SQL • Python • Streamlit • Plotly")