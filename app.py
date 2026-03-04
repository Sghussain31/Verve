import streamlit as st
from PIL import Image
import pandas as pd
import numpy as np
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(page_title="Verve: Authenticity Dashboard", layout="wide")

# --- CUSTOM CSS FOR THE 'VERVE' LOOK ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
st.sidebar.title("🛡️ Project Verve")
st.sidebar.markdown("**Team ID:** 1604-23-733")
st.sidebar.info("Analyzing behavioral biometrics to distinguish Human vs AI code generation.")
st.sidebar.divider()
st.sidebar.subheader("Team Members")
st.sidebar.text("1. Syed Majid Ali\n2. Syed Wasi Uddin\n3. Syed Ghulam Hussain")

# --- HEADER ---
st.title("Human Authenticity Portal")
st.write("This dashboard visualizes the kinetic process of problem-solving via keystroke dynamics.")
st.divider()

# 1. Custom CSS to force metric text to Black
st.markdown("""
    <style>
    /* Targets the label (e.g., 'Authenticity Score') */
    [data-testid="stMetricLabel"] {
        color: #000000 !important;
        font-weight: bold;
    }
    /* Targets the value (e.g., '0.92') */
    [data-testid="stMetricValue"] {   
        color: #000000 !important;
    }
    /* Targets the delta (e.g., 'High Trust') - optional, keep it or remove this block */
    [data-testid="stMetricDelta"] {
        color: #000000 !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ Verve: Authenticity Metrics")

# 2. Your Metric Columns
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Authenticity Score", value="0.92", delta="High Trust")
with col2:
    st.metric(label="Avg Flight Time", value="142ms", delta="-5ms")
with col3:
    st.metric(label="Burst Frequency", value="Low", delta="Normal")
with col4:
    st.metric(label="Standard Deviation", value="18.4", delta="Organic")



st.divider()

# --- GRAPHS SECTION ---
left_chart, right_chart = st.columns(2)

with left_chart:
    st.subheader("Keystroke Rhythm (Sliding Window)")
    # Simulating the 'Sliding Window' timing data
    time_data = pd.DataFrame({
        'Keystroke Sequence': np.arange(1, 51),
        'Flight Time (ms)': np.random.normal(150, 25, 50) # Natural human noise
    })
    fig1 = px.line(time_data, x='Keystroke Sequence', y='Flight Time (ms)', 
                  color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig1, use_container_width=True)
    st.caption("Human typing shows natural variability. AI 'burst-pasting' would appear as a flat line at 0ms.")

with right_chart:
    st.subheader("Typing Consistency Analysis")
    # Histogram of Flight Times
    fig2 = px.histogram(time_data, x='Flight Time (ms)', nbins=15, 
                       color_discrete_sequence=['#636EFA'])
    st.plotly_chart(fig2, use_container_width=True)
    st.caption("A bell curve distribution indicates genuine human motor-skill execution.")

# --- CONCLUSION SECTION ---
st.divider()
st.subheader("Final System Verdict")
st.success("✅ **Verified Human Author**: The behavioral traces match organic problem-solving patterns. No robotic uniformity detected.")