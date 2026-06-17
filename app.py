import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
from datetime import datetime, timedelta

st.set_page_config(page_title="Cleanroom Contamination Intelligence Agent", layout="wide")
st.title("🛡️ Cleanroom Contamination Intelligence Agent")
st.markdown("**ISO 14644-1 Classified Environment Guardian** - Particle Count Integrity Monitor")

# Sidebar for inputs
st.sidebar.header("Real-Time Particle Counter Feeds")
particle_01 = st.sidebar.number_input("0.1 µm particles/m³", value=850, min_value=0)
particle_03 = st.sidebar.number_input("0.3 µm particles/m³", value=320, min_value=0)
particle_05 = st.sidebar.number_input("0.5 µm particles/m³", value=95, min_value=0)
particle_10 = st.sidebar.number_input("1.0 µm particles/m³", value=28, min_value=0)
particle_50 = st.sidebar.number_input("5.0 µm particles/m³", value=4, min_value=0)

occupancy = st.sidebar.slider("Current Occupancy (persons)", 0, 20, 7)
door_events = st.sidebar.number_input("Recent Door Open Events (last hour)", 0, 15, 3)
filter_dp = st.sidebar.number_input("HEPA/ULPA Filter ΔP (Pa)", value=180.0, min_value=0.0, step=0.5)

# ISO Class limits example (ISO 5 / Class 100)
iso_limits = {
    "ISO Class": ["ISO 5", "ISO 6", "ISO 7"],
    "0.1µm (/m³)": [100000, None, None],
    "0.3µm (/m³)": [10000, 100000, None],
    "0.5µm (/m³)": [3520, 35200, 352000],
    "1.0µm (/m³)": [832, 8320, 83200],
    "5.0µm (/m³)": [29, 293, 2930]
}
limits_df = pd.DataFrame(iso_limits)

# Current readings
current_data = {
    "Channel": ["0.1µm", "0.3µm", "0.5µm", "1.0µm", "5.0µm"],
    "Measured Count (/m³)": [particle_01, particle_03, particle_05, particle_10, particle_50],
    "ISO 5 Limit (/m³)": [100000, 10000, 3520, 832, 29],
    "Status": ["Compliant" if c < l else "EXCEEDS" for c, l in zip([particle_01, particle_03, particle_05, particle_10, particle_50], [100000, 10000, 3520, 832, 29])]
}
current_df = pd.DataFrame(current_data)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Current Particle Counts & Compliance")
    st.dataframe(current_df, hide_index=True, use_container_width=True)
    
    st.subheader("ISO 14644-1 Cleanliness Class Limits")
    st.dataframe(limits_df, hide_index=True)

with col2:
    st.subheader("Environmental Status")
    compliant = all([particle_01 < 100000, particle_03 < 10000, particle_05 < 3520, particle_10 < 832, particle_50 < 29])
    if compliant:
        st.success("✅ **ISO Class 5 Compliance Maintained**")
    else:
        st.error("🚨 **Non-Compliance Detected** - Initiate Contamination Control Protocol")
    
    st.metric("HEPA Filter Differential Pressure", f"{filter_dp} Pa", delta="+12 Pa (24h)" if filter_dp > 200 else "Stable")
    st.metric("Positive Pressure Cascade", "18.5 Pa", delta="Within ≥12.5 Pa spec")
    st.metric("Air Changes per Hour (ACH)", "28", delta="Optimal for occupancy")

# Trend Simulation
st.subheader("Particle Count Trends (Simulated Last 2 Hours)")
times = pd.date_range(end=datetime.now(), periods=120, freq='min')
np.random.seed(42)
base_05 = 60 + np.sin(np.linspace(0, 8, 120)) * 15
trend_data = pd.DataFrame({
    "Time": times,
    "0.5µm": base_05 + np.random.normal(0, 8, 120),
    "5.0µm": np.random.poisson(3, 120)
})

fig = px.line(trend_data, x="Time", y=["0.5µm", "5.0µm"], title="Particle Concentration Trends - ISO 14644 Monitoring")
st.plotly_chart(fig, use_container_width=True)

# Contamination Analysis
st.subheader("Contamination Plume Analysis & Root Cause Ranking")
events = ["Gowning Protocol Violation", "Door Open / Airlock Breach", "Equipment Cycle / Material Transfer", "HVAC / Filter Saturation", "Personnel Movement"]
probs = [0.42, 0.31, 0.14, 0.08, 0.05]
analysis_df = pd.DataFrame({"Root Cause Candidate": events, "Probability (%)": [p*100 for p in probs]})
st.dataframe(analysis_df.sort_values("Probability (%)", ascending=False), hide_index=True)

if door_events > 4:
    st.warning("🔴 High correlation between door events and 0.5µm particle excursion detected.")

# Optimization Recommendations
st.subheader("Dynamic Optimization & ISO 14644-2 Recommendations")
st.markdown("""
**Immediate Actions:**
- Increase ACH to 32 if occupancy exceeds 8 persons.
- Schedule HEPA integrity test and potential replacement in **11 days** (ΔP trend projection).
- Conduct targeted gowning retraining for identified repeat personnel.
""")

if st.button("📄 Generate ISO 14644-2 Audit-Ready Compliance Report"):
    report_text = f"""ISO 14644-2 Compliance Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Cleanroom Classification: ISO Class 5
Overall Compliance: {'Compliant' if compliant else 'Action Required'}
Max 0.5µm Particle Count: {particle_05} /m³ (Limit: 3520)
Filter ΔP: {filter_dp} Pa
Recommendations: Dynamic ACH adjustment and proactive filter management implemented.
    """
    st.text_area("Report Preview", report_text, height=250)
    st.download_button("Download Full Report (.txt)", report_text, file_name=f"cleanroom_compliance_{datetime.now().strftime('%Y%m%d')}.txt")

st.sidebar.markdown("---\n**Cleanroom Contamination Intelligence Agent v1.0**  \nISO 14644-1 / ISO 14644-2 Compliant  \n*For demonstration purposes only*")