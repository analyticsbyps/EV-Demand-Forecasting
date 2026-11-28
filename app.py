
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="EV Anomaly Detection Dashboard",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ EV Charging Anomaly Detection Dashboard")
st.markdown("Monitor unusual EV charging sessions and investigate potential misuse.")

DATA_FOLDER = os.path.dirname(os.path.abspath(__file__))

df = pd.read_csv(os.path.join(DATA_FOLDER, "anomaly_data.csv"))
flagged = pd.read_csv(os.path.join(DATA_FOLDER, "task11_flagged_sessions.csv"))
categories = pd.read_csv(os.path.join(DATA_FOLDER, "task11_anomaly_category_summary.csv"))
root_cause = pd.read_csv(os.path.join(DATA_FOLDER, "task11_root_cause_analysis.csv"))

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Station Region",
    sorted(df["station_region"].dropna().unique()),
    default=sorted(df["station_region"].dropna().unique())
)

chargers = st.sidebar.multiselect(
    "Charger Type",
    sorted(df["charger_type"].dropna().unique()),
    default=sorted(df["charger_type"].dropna().unique())
)

users = st.sidebar.multiselect(
    "User Type",
    sorted(df["user_type"].dropna().unique()),
    default=sorted(df["user_type"].dropna().unique())
)

filtered = df[
    df["station_region"].isin(regions) &
    df["charger_type"].isin(chargers) &
    df["user_type"].isin(users)
]

filtered_flagged = filtered[filtered["is_anomaly"] == 1]

# KPI metrics
st.subheader("Key Performance Indicators")

total = len(filtered)
anomalies = len(filtered_flagged)
normal = total - anomalies
rate = (anomalies / total * 100) if total else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sessions", f"{total:,}")
c2.metric("Normal Sessions", f"{normal:,}")
c3.metric("Flagged Sessions", f"{anomalies:,}")
c4.metric("Anomaly Rate", f"{rate:.2f}%")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Normal vs Anomalous Sessions")
    fig, ax = plt.subplots()
    ax.bar(
        ["Normal", "Anomalous"],
        [normal, anomalies]
    )
    ax.set_ylabel("Number of Sessions")
    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("Anomaly Categories")
    category_counts = (
        filtered_flagged["anomaly_category"]
        .value_counts()
    )
    fig, ax = plt.subplots()
    category_counts.plot(kind="bar", ax=ax)
    ax.set_ylabel("Number of Sessions")
    ax.set_xlabel("Category")
    plt.xticks(rotation=25, ha="right")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

st.divider()

# Charger analysis
st.subheader("Anomalies by Charger Type")

charger_analysis = filtered.groupby("charger_type").agg(
    total_sessions=("session_id", "count"),
    flagged_sessions=("is_anomaly", "sum")
)

charger_analysis["anomaly_percentage"] = (
    charger_analysis["flagged_sessions"] /
    charger_analysis["total_sessions"] * 100
).round(2)

st.dataframe(charger_analysis, use_container_width=True)

# Regional analysis
st.subheader("Anomalies by Region")

region_analysis = filtered.groupby("station_region").agg(
    total_sessions=("session_id", "count"),
    flagged_sessions=("is_anomaly", "sum")
)

region_analysis["anomaly_percentage"] = (
    region_analysis["flagged_sessions"] /
    region_analysis["total_sessions"] * 100
).round(2)

st.dataframe(region_analysis, use_container_width=True)

# Flagged session table
st.divider()
st.subheader("Flagged Charging Sessions")

st.caption(
    "These sessions are unusual candidates for review, not confirmed fraud."
)

display_columns = [
    "session_id",
    "customer_id",
    "station_id",
    "charger_type",
    "user_type",
    "station_region",
    "session_duration_minutes",
    "energy_kwh",
    "price_per_kwh",
    "total_cost",
    "anomaly_score",
    "anomaly_category"
]

st.dataframe(
    filtered_flagged[display_columns].sort_values(
        "anomaly_score"
    ),
    use_container_width=True
)

# Download
csv = filtered_flagged.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Flagged Sessions",
    data=csv,
    file_name="filtered_flagged_sessions.csv",
    mime="text/csv"
)

st.info(
    "The Isolation Forest model flags unusual charging patterns. "
    "Flagged sessions require manual investigation and should not "
    "be treated as confirmed fraud."
)
