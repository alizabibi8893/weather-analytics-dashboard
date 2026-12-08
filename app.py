
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Weather Forecast Dashboard",
    page_icon="🌤️",
    layout="wide"
)

# CUSTOM CSS DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F1F7FD;
    color: #304B65;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background-color: #E0EEFA;
}

h1 {
    color: #226B9F !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #347FAF !important;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 23px;
    border-radius: 17px;
    border: 1px solid #D7E9F7;
    box-shadow: 0 4px 12px rgba(50,100,150,0.08);
}

[data-testid="stMetricValue"] {
    color: #2687C5;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: #65829A;
}

.stButton button {
    background-color: #328BC5;
    color: white;
    border-radius: 10px;
    border: none;
}

[data-testid="stFileUploader"] {
    background: white;
    border-radius: 13px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR
st.sidebar.markdown("# 🌤️ Weather")
st.sidebar.markdown("### Forecast Dashboard")
st.sidebar.markdown("---")

st.sidebar.subheader("Upload Weather Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Dashboard Sections")
st.sidebar.write("🌡️ Temperature Analysis")
st.sidebar.write("📈 Weather Trends")
st.sidebar.write("📋 Weather Records")

st.sidebar.markdown("---")
st.sidebar.caption("Weather Analytics | Python Project")


# MAIN HEADER
st.title("🌤️ Weather Forecast Dashboard")
st.write("Monitor and analyze your daily weather readings.")
st.markdown("---")


# WELCOME SCREEN
if uploaded_file is None:

    st.subheader("Welcome to Weather Analytics")

    st.info("Please upload your weather CSV file from the sidebar.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🌡️ Temperature")
        st.write("Analyze daily temperature readings.")

    with col2:
        st.markdown("### 📈 Weather Trends")
        st.write("Explore temperature changes through charts.")

    with col3:
        st.markdown("### 📊 Data Analysis")
        st.write("Understand your weather data.")

else:

    try:
        df = pd.read_csv(uploaded_file)
        df.columns = df.columns.str.strip()

        # FIND TEMPERATURE COLUMN
        temp_col = next(
            (c for c in df.columns if "temp" in c.lower()),
            None
        )

        # FIND DATE COLUMN
        date_col = next(
            (c for c in df.columns if "date" in c.lower()),
            None
        )

        if temp_col is None:
            st.error("Please include a Temperature column in your CSV.")

        else:
            df[temp_col] = pd.to_numeric(
                df[temp_col], errors="coerce"
            )
            df = df.dropna(subset=[temp_col]).copy()

            if df.empty:
                st.error("No valid temperature readings found.")

            else:
                average = df[temp_col].mean()
                highest = df[temp_col].max()
                lowest = df[temp_col].min()

                # WEATHER OVERVIEW
                st.subheader("☀️ Weather Overview")

                c1, c2, c3, c4 = st.columns(4)

                c1.metric("🌡️ Average", f"{average:.1f} °C")
                c2.metric("🔥 Highest", f"{highest:.1f} °C")
                c3.metric("❄️ Lowest", f"{lowest:.1f} °C")
                c4.metric("📅 Readings", len(df))

                st.markdown("---")

                # PREPARE CHART DATA
                st.subheader("📈 Temperature Trends")

                if date_col:
                    df[date_col] = pd.to_datetime(
                        df[date_col], errors="coerce"
                    )
                    chart_df = df.dropna(subset=[date_col]).sort_values(
                        date_col
                    )
                    x_axis = date_col
                else:
                    chart_df = df.copy()
                    chart_df["Reading"] = range(1, len(df) + 1)
                    x_axis = "Reading"

                if not chart_df.empty:

                    fig = px.line(
                        chart_df,
                        x=x_axis,
                        y=temp_col,
                        markers=True,
                        title="Daily Temperature Changes"
                    )

                    fig.update_traces(
                        line=dict(color="#318BC5", width=3),
                        marker=dict(size=8)
                    )

                    fig.update_layout(
                        plot_bgcolor="white",
                        paper_bgcolor="white",
                        font_color="#41647D",
                        title_font_color="#2476AA",
                        xaxis_title="Date / Reading",
                        yaxis_title="Temperature (°C)"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # DISTRIBUTION
                st.subheader("📊 Temperature Distribution")

                hist = px.histogram(
                    df,
                    x=temp_col,
                    nbins=12,
                    color_discrete_sequence=["#66AFE0"],
                    title="Temperature Distribution"
                )

                hist.update_layout(
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    font_color="#41647D"
                )

                st.plotly_chart(
                    hist,
                    use_container_width=True
                )

                # SUMMARY
                st.markdown("---")
                st.subheader("📝 Weather Analysis Summary")

                st.write(
                    f"Average temperature: {average:.2f} °C"
                )
                st.write(
                    f"Highest temperature: {highest:.2f} °C"
                )
                st.write(
                    f"Lowest temperature: {lowest:.2f} °C"
                )

                # DATA TABLE
                st.markdown("---")
                st.subheader("📋 Weather Data Records")

                st.dataframe(
                    df,
                    use_container_width=True
                )

                # DOWNLOAD RESULTS
                csv_data = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇️ Download Weather Data",
                    data=csv_data,
                    file_name="weather_analysis.csv",
                    mime="text/csv"
                )

                st.success("Weather analysis completed successfully!")

    except Exception as e:
        st.error(f"Unable to process CSV: {e}")


# FOOTER
st.markdown("---")
st.caption("Weather Analytics Dashboard | Built with Python, Pandas, Plotly & Streamlit")
