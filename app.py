import streamlit as st
import pandas as pd
import plotly.express as px
from io import StringIO

st.set_page_config(
    page_title="Weather Analytics",
    page_icon="🌤️",
    layout="wide"
)

# Dark blue dashboard styling
st.markdown("""
<style>
.stApp {
    background: #101827;
    color: white;
}
[data-testid="stMetric"] {
    background: #1d2b43;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #344663;
}
h1, h2, h3 {
    color: #78b7ff !important;
}
section[data-testid="stSidebar"] {
    background: #17243a;
}
.stButton button {
    background: #2563eb;
    color: white;
    border-radius: 9px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌤️ Weather Analytics Dashboard")
st.caption("PYTHON PROJECT | WEATHER / CSV DATA ANALYZER")

st.sidebar.title("⚙️ Dashboard Menu")
st.sidebar.write("Upload your weather data below.")

uploaded_file = st.sidebar.file_uploader(
    "Upload Weather CSV",
    type=["csv"]
)

# Sample data option
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.info("Please upload a CSV file to start analysis.")
    if st.button("Try Sample Weather Data"):
        sample = pd.DataFrame({
            "date": pd.date_range("2026-11-01", periods=10),
            "temperature": [20, 22, 21, 25, 27, 24, 29, 30, 28, 32],
            "humidity": [65, 60, 62, 58, 55, 61, 50, 48, 53, 45],
            "rainfall": [2, 0, 1, 0, 0, 3, 0, 0, 1, 0]
        })
        df = sample
    else:
        st.stop()

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Check required column
if "temperature" not in df.columns:
    st.error("CSV must contain a 'temperature' column.")
    st.stop()

# Convert data
df["temperature"] = pd.to_numeric(
    df["temperature"], errors="coerce"
)

df = df.dropna(subset=["temperature"])

if df.empty:
    st.error("No valid temperature readings found.")
    st.stop()

if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Calculate statistics
avg_temp = df["temperature"].mean()
max_temp = df["temperature"].max()
min_temp = df["temperature"].min()
total_records = len(df)

# Top metrics
st.subheader("📊 Weather Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🌡️ Average Temperature", f"{avg_temp:.1f} °C")
c2.metric("🔥 Maximum Temperature", f"{max_temp:.1f} °C")
c3.metric("❄️ Minimum Temperature", f"{min_temp:.1f} °C")
c4.metric("📁 Total Records", total_records)

st.divider()

# Highest and lowest dates
st.subheader("📌 Temperature Details")

col1, col2 = st.columns(2)

max_row = df.loc[df["temperature"].idxmax()]
min_row = df.loc[df["temperature"].idxmin()]

with col1:
    st.success(f"Highest Temperature: {max_temp:.1f} °C")
    if "date" in df.columns:
        st.write("Date:", max_row["date"])

with col2:
    st.info(f"Lowest Temperature: {min_temp:.1f} °C")
    if "date" in df.columns:
        st.write("Date:", min_row["date"])

st.divider()

# Temperature graph
st.subheader("📈 Temperature Trends")

if "date" in df.columns and df["date"].notna().any():
    chart_df = df.dropna(subset=["date"]).sort_values("date")
    fig = px.line(
        chart_df,
        x="date",
        y="temperature",
        markers=True,
        title="Temperature Over Time"
    )
else:
    chart_df = df.reset_index()
    fig = px.line(
        chart_df,
        x="index",
        y="temperature",
        markers=True,
        title="Temperature Readings"
    )

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#1d2b43",
    plot_bgcolor="#1d2b43",
    font_color="white"
)
st.plotly_chart(fig, use_container_width=True)

# Additional weather information
st.subheader("🌧️ Other Weather Statistics")

a, b = st.columns(2)

with a:
    if "humidity" in df.columns:
        humidity = pd.to_numeric(df["humidity"], errors="coerce")
        st.metric("💧 Average Humidity", f"{humidity.mean():.1f}%")
    else:
        st.write("Humidity data not available.")

with b:
    if "rainfall" in df.columns:
        rainfall = pd.to_numeric(df["rainfall"], errors="coerce")
        st.metric("🌧️ Total Rainfall", f"{rainfall.sum():.1f}")
    else:
        st.write("Rainfall data not available.")

# Trend analysis
st.subheader("🔍 Weather Trend Analysis")

if len(df) > 1:
    first = df["temperature"].iloc[0]
    last = df["temperature"].iloc[-1]
    difference = last - first

    if difference > 0:
        st.success(f"Temperature is increasing by {difference:.1f} °C.")
    elif difference < 0:
        st.info(f"Temperature is decreasing by {abs(difference):.1f} °C.")
    else:
        st.info("Temperature is stable.")

# Data table
st.subheader("📋 Weather Data Table")
st.dataframe(df, use_container_width=True)

# Download report
report = f"""
WEATHER ANALYSIS REPORT
Average Temperature: {avg_temp:.2f} C
Maximum Temperature: {max_temp:.2f} C
Minimum Temperature: {min_temp:.2f} C
Total Records: {total_records}
"""

st.download_button(
    "📥 Download Analysis Report",
    data=report,
    file_name="weather_analysis.txt",
    mime="text/plain"
)

st.caption("Weather/CSV Data Analyzer | Python Semester Project")
