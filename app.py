
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Weather Forecast Dashboard",
    page_icon="🌤️",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #07152F;
    color: white;
}
[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background: #10264D;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
h1, h2, h3, p, label {
    color: white;
}
.hero {
    background:
      linear-gradient(110deg, rgba(7,21,55,.94),
      rgba(23,61,125,.72)),
      linear-gradient(135deg, #18366D, #07152F);
    border-radius: 18px;
    padding: 30px;
    min-height: 220px;
    border: 1px solid #34558B;
    color: white;
}
.hero h1 {
    color: white !important;
    font-size: 32px;
}
.hero p {
    color: #DCE9FF;
}
.weather-panel {
    background: linear-gradient(160deg, #102B65, #07152F);
    border: 1px solid #34558B;
    border-radius: 18px;
    padding: 25px;
    min-height: 220px;
    text-align: center;
    color: white;
}
.weather-panel h2 {
    color: white !important;
}
.metric-card {
    background: white;
    border-radius: 15px;
    padding: 18px;
    color: #17345B;
    border: 1px solid #D9E5F5;
    min-height: 105px;
}
.metric-card h4 {
    color: #63758E;
    font-size: 14px;
    margin: 0;
}
.metric-card h2 {
    color: #1766B1 !important;
    margin: 8px 0 0 0;
}
.section-title {
    color: white;
    font-size: 23px;
    font-weight: 700;
    margin-top: 24px;
    margin-bottom: 12px;
}
.stButton button {
    background: #2568C7;
    color: white;
    border-radius: 10px;
    border: none;
}
[data-testid="stFileUploader"] {
    background: white;
    border-radius: 12px;
    padding: 12px;
}
[data-testid="stFileUploader"] * {
    color: #17345B !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.markdown("# 🌤️ Weather")
st.sidebar.markdown("### Forecast Dashboard")
st.sidebar.markdown("---")
st.sidebar.subheader("Upload Weather Data")

uploaded_file = st.sidebar.file_uploader(
    "Choose your CSV file",
    type=["csv"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Dashboard Sections")
st.sidebar.write("🌡️ Temperature Analysis")
st.sidebar.write("📈 Weather Trends")
st.sidebar.write("📊 Data Distribution")
st.sidebar.write("📋 Weather Records")
st.sidebar.markdown("---")
st.sidebar.caption("Python | Pandas | Plotly | Streamlit")

# ---------- READ CSV ----------
df = None
temp_col = None
date_col = None
average = highest = lowest = None

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        df.columns = df.columns.str.strip()

        temp_col = next(
            (c for c in df.columns if "temp" in c.lower()),
            None
        )
        date_col = next(
            (c for c in df.columns if "date" in c.lower()),
            None
        )

        if temp_col is None:
            st.error("CSV file must contain a Temperature column.")
            df = None
        else:
            df[temp_col] = pd.to_numeric(
                df[temp_col], errors="coerce"
            )
            df = df.dropna(subset=[temp_col]).copy()

            if df.empty:
                st.error("No valid temperature readings found.")
                df = None
            else:
                average = df[temp_col].mean()
                highest = df[temp_col].max()
                lowest = df[temp_col].min()

    except Exception as e:
        st.error(f"Could not read CSV: {e}")
        df = None

# ---------- MAIN HEADER ----------
left, right = st.columns([2.2, 1])

with left:
    st.markdown("""
    <div class="hero">
      <p>WEATHER ANALYTICS</p>
      <h1>🌤️ Weather Forecast Dashboard</h1>
      <h3>Welcome to your Weather Station</h3>
      <p>Monitor and analyze your daily weather readings.</p>
      <p>Temperature • Trends • Data Analysis</p>
    </div>
    """, unsafe_allow_html=True)

with right:
    if df is not None:
        panel_temp = f"{average:.1f}°C"
        panel_text = "Average Temperature"
    else:
        panel_temp = "--°C"
        panel_text = "Upload CSV to begin"

    st.markdown(f"""
    <div class="weather-panel">
      <div style="font-size:38px;">🌦️</div>
      <h2>{panel_temp}</h2>
      <p>{panel_text}</p>
      <hr style="border-color:#34558B;">
      <p>WEATHER FORECAST</p>
      <p>CSV DATA ANALYSIS</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- OVERVIEW ----------
st.markdown('<div class="section-title">☀️ Weather Overview</div>',
            unsafe_allow_html=True)

if df is not None:
    m1, m2, m3, m4 = st.columns(4)

    metrics = [
        ("🌡️ Average", f"{average:.1f} °C"),
        ("🔥 Highest", f"{highest:.1f} °C"),
        ("❄️ Lowest", f"{lowest:.1f} °C"),
        ("📅 Readings", str(len(df)))
    ]

    for col, (label, value) in zip([m1, m2, m3, m4], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
              <h4>{label}</h4>
              <h2>{value}</h2>
            </div>
            """, unsafe_allow_html=True)
else:
    st.info("Upload your weather CSV file from the left sidebar to see your analysis.")

# ---------- CHARTS ----------
if df is not None:
    st.markdown('<div class="section-title">📈 Temperature Trends</div>',
                unsafe_allow_html=True)

    chart_df = df.copy()

    if date_col:
        chart_df[date_col] = pd.to_datetime(
            chart_df[date_col], errors="coerce"
        )
        chart_df = chart_df.dropna(subset=[date_col]).sort_values(date_col)
        x_axis = date_col
    else:
        chart_df["Reading"] = range(1, len(chart_df) + 1)
        x_axis = "Reading"

    if not chart_df.empty:
        fig = px.line(
            chart_df,
            x=x_axis,
            y=temp_col,
            markers=True,
            title="Daily Temperature"
        )
        fig.update_traces(
            line=dict(color="#246BC1", width=3),
            marker=dict(size=8)
        )
        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#17345B",
            title_font_color="#17345B",
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig, use_container_width=True)

    chart_left, chart_right = st.columns(2)

    with chart_left:
        st.markdown('<div class="section-title">📊 Temperature Distribution</div>',
                    unsafe_allow_html=True)
        hist = px.histogram(
            df,
            x=temp_col,
            nbins=12,
            color_discrete_sequence=["#397CC8"],
            title="Temperature Distribution"
        )
        hist.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#17345B",
            title_font_color="#17345B"
        )
        st.plotly_chart(hist, use_container_width=True)

    with chart_right:
        st.markdown('<div class="section-title">📝 Analysis Summary</div>',
                    unsafe_allow_html=True)
        st.markdown(f"""
        <div class="metric-card">
          <h4>Average Temperature</h4>
          <h2>{average:.2f} °C</h2>
          <hr>
          <h4>Highest Temperature</h4>
          <h2>{highest:.2f} °C</h2>
          <hr>
          <h4>Lowest Temperature</h4>
          <h2>{lowest:.2f} °C</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">📋 Weather Data Records</div>',
                unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)

    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download Weather Analysis",
        data=csv_data,
        file_name="weather_analysis.csv",
        mime="text/csv"
    )

    st.success("Weather analysis completed successfully!")

st.markdown("---")
st.caption("Weather Forecast Dashboard | Built with Python, Pandas, Plotly & Streamlit")
