import streamlit as st
import pandas as pd
from charts import plot_all
from filters import apply_filters

st.set_page_config(page_title="MPG Cars Dashboard", layout="wide", page_icon="🚗")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.hero-block {
    background: linear-gradient(135deg, #0a0a0f 0%, #12121f 50%, #0d1a2e 100%);
    border-radius: 16px;
    padding: 2rem 2.5rem 1.5rem;
    margin-bottom: 1.5rem;
    border: 1px solid #1e2d47;
}
.hero-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 52px;
    letter-spacing: 4px;
    color: #e8f1fb;
    margin: 0;
    line-height: 1;
}
.hero-sub {
    font-size: 13px;
    color: #5a8ab8;
    margin-top: 6px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* ── KPI cards ── */
[data-testid="stMetric"] {
    border-radius: 12px;
    padding: 1rem 1.25rem !important;
    border: 1px solid transparent;
    position: relative;
    overflow: hidden;
}

/* Total Cars — blue */
[data-testid="stMetric"]:nth-of-type(1) {
    background: linear-gradient(135deg, #0d1e36 0%, #0a1628 100%);
    border-color: #1e4a7a;
    box-shadow: 0 0 18px rgba(55,138,221,0.18);
}
[data-testid="stMetric"]:nth-of-type(1) [data-testid="stMetricValue"] {
    color: #378ADD !important;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 38px !important;
    letter-spacing: 2px;
}
[data-testid="stMetric"]:nth-of-type(1) label {
    color: #5a8ab8 !important;
    font-size: 11px !important;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

/* Avg MPG — green */
[data-testid="stMetric"]:nth-of-type(2) {
    background: linear-gradient(135deg, #0a1f18 0%, #081710 100%);
    border-color: #0f6e56;
    box-shadow: 0 0 18px rgba(29,158,117,0.18);
}
[data-testid="stMetric"]:nth-of-type(2) [data-testid="stMetricValue"] {
    color: #1D9E75 !important;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 38px !important;
    letter-spacing: 2px;
}
[data-testid="stMetric"]:nth-of-type(2) label {
    color: #3d9e7a !important;
    font-size: 11px !important;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

/* Avg HP — amber/yellow */
[data-testid="stMetric"]:nth-of-type(3) {
    background: linear-gradient(135deg, #1f1500 0%, #160f00 100%);
    border-color: #7a5010;
    box-shadow: 0 0 18px rgba(239,159,39,0.18);
}
[data-testid="stMetric"]:nth-of-type(3) [data-testid="stMetricValue"] {
    color: #EF9F27 !important;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 38px !important;
    letter-spacing: 2px;
}
[data-testid="stMetric"]:nth-of-type(3) label {
    color: #b07a30 !important;
    font-size: 11px !important;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

/* Avg Weight — coral/red */
[data-testid="stMetric"]:nth-of-type(4) {
    background: linear-gradient(135deg, #1f0a08 0%, #160605 100%);
    border-color: #7a2a20;
    box-shadow: 0 0 18px rgba(216,90,48,0.18);
}
[data-testid="stMetric"]:nth-of-type(4) [data-testid="stMetricValue"] {
    color: #D85A30 !important;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 38px !important;
    letter-spacing: 2px;
}
[data-testid="stMetric"]:nth-of-type(4) label {
    color: #a04030 !important;
    font-size: 11px !important;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

section[data-testid="stSidebar"] { background: #0d0d18; border-right: 1px solid #1e2d47; }
section[data-testid="stSidebar"] .stMarkdown p { color: #8ab0d0; }
h2, h3 { font-family: 'Bebas Neue', sans-serif; letter-spacing: 2px; color: #c8dff5; }
</style>
""", unsafe_allow_html=True)

# Hero header
st.markdown("""
<div class="hero-block">
  <div class="hero-title">🚗 MPG Cars Dashboard</div>
  <div class="hero-sub">Auto Performance Analytics · 1970–1982</div>
</div>
""", unsafe_allow_html=True)

# Load data
df = pd.read_csv("data/mpg.txt")
df["horsepower"] = pd.to_numeric(df["horsepower"], errors="coerce")
df = df.dropna()

# Filters
filtered_df = apply_filters(df)

# KPI cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("🚘 Total Cars", len(filtered_df))
c2.metric("⛽ Avg MPG", round(filtered_df["mpg"].mean(), 1))
c3.metric("⚡ Avg HP", round(filtered_df["horsepower"].mean(), 1))
c4.metric("⚖️ Avg Weight", f"{round(filtered_df['weight'].mean()):,} lbs")

st.markdown("---")

# All charts
plot_all(filtered_df)
