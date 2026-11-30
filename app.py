import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="OrbitGuard | Space Debris Predictor",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: #e6edf7;
}
[data-testid="stSidebar"] {
    background-color: #0d1b2a;
}
h1, h2, h3 {
    color: #e6f1ff;
}
.metric-card {
    background: #11243a;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #203b59;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🛰️ OrbitGuard")
st.sidebar.caption("AI-Powered Space Debris Tracking")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Satellite Tracking",
        "3D Orbit Visualization",
        "Collision Monitoring",
        "AI Risk Prediction",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Space Situational Awareness System")
st.sidebar.caption("Project Prototype | 2026–27")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("🛰️ Space Debris Monitoring Dashboard")

    st.markdown(
        "### Tracking orbital objects and monitoring potential close approaches."
    )

    st.info(
        "Welcome to OrbitGuard. This platform is designed to combine "
        "orbital data, collision screening and machine learning."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Tracked Objects", "—")

    with col2:
        st.metric("Conjunction Events", "—")

    with col3:
        st.metric("High Risk Alerts", "—")

    with col4:
        st.metric("Model Accuracy", "Not trained")

    st.divider()

    st.subheader("System Overview")

    left, right = st.columns(2)

    with left:
        st.markdown("#### Project Modules")
        st.markdown("""
        - Orbital data collection
        - TLE data processing
        - Satellite orbit propagation
        - Conjunction detection
        - Machine learning risk prediction
        """)

    with right:
        st.markdown("#### Current Development Status")
        st.markdown("""
        - Website interface: Initial development
        - Live orbital data: Pending integration
        - Collision detection: Pending implementation
        - AI model: Pending training
        """)

    st.warning(
        "No operational collision predictions are currently available. "
        "Metrics will be populated after the relevant modules are implemented."
    )

# ---------------- SATELLITE TRACKING ----------------

elif page == "Satellite Tracking":

    st.title("🛰️ Satellite Tracking")
    st.write("Explore orbital objects and their available information.")

    st.info("Live TLE data integration will be added in a later step.")

    st.dataframe(
        pd.DataFrame(columns=[
            "Object Name",
            "NORAD ID",
            "Inclination",
            "Altitude (km)",
            "Orbital Period (min)"
        ]),
        use_container_width=True
    )

# ---------------- 3D ORBIT VISUALIZATION ----------------

elif page == "3D Orbit Visualization":

    st.title("🌍 3D Orbit Visualization")

    st.write("Interactive three-dimensional orbital visualization.")

    st.info("Real satellite orbit propagation will be connected here.")

    fig = go.Figure()

    fig.add_trace(go.Scatter3d(
        x=[0],
        y=[0],
        z=[0],
        mode="markers",
        marker=dict(size=12, color="royalblue"),
        name="Earth"
    ))

    fig.update_layout(
        template="plotly_dark",
        scene=dict(
            xaxis_title="X (km)",
            yaxis_title="Y (km)",
            zaxis_title="Z (km)",
            aspectmode="cube"
        ),
        paper_bgcolor="#07111f",
        height=600
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- COLLISION MONITORING ----------------

elif page == "Collision Monitoring":

    st.title("⚠️ Collision Monitoring")

    st.write("Monitor potential close approaches between orbital objects.")

    st.info("Conjunction detection and TCA calculations will be integrated here.")

    st.dataframe(
        pd.DataFrame(columns=[
            "Object 1",
            "Object 2",
            "Time of Closest Approach",
            "Miss Distance (km)",
            "Relative Velocity (km/s)",
            "Risk Level"
        ]),
        use_container_width=True
    )

# ---------------- AI RISK PREDICTION ----------------

elif page == "AI Risk Prediction":

    st.title("🤖 AI Collision Risk Prediction")

    st.write("Machine learning-based assessment of conjunction risk.")

    st.info("Random Forest and Gradient Boosting models will be integrated here.")

    st.markdown("#### Planned model inputs")
    st.markdown("""
    - Miss distance
    - Relative velocity
    - TLE age
    - Orbital altitude
    - Object size class
    """)

    st.warning("The AI model has not yet been trained.")

# ---------------- ABOUT PROJECT ----------------

elif page == "About Project":

    st.title("About OrbitGuard")

    st.subheader("AI-Powered Space Debris Tracking & Collision Predictor")

    st.write("""
    OrbitGuard is a space technology and data analytics project
    designed to monitor orbital objects and identify potential
    close-approach events.
    """)

    st.markdown("#### Technologies")
    st.markdown("""
    - Python
    - Pandas and NumPy
    - SGP4 and Skyfield
    - SciPy KD-Trees
    - Scikit-learn
    - Streamlit
    - Plotly
    """)

    st.markdown("#### Project Objectives")
    st.markdown("""
    1. Process orbital TLE data.
    2. Detect potential conjunction events.
    3. Estimate collision risk using machine learning.
    4. Visualize orbital information through an interactive dashboard.
    """)