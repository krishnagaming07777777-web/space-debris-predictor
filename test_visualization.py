
import plotly.graph_objects as go

from test_data import clean_df
from src.orbit_propagator import propagate_orbit

# Calculate ISS positions
orbit_df = propagate_orbit(
    clean_df,
    hours=24,
    interval_minutes=10
)

# Create 3D orbit visualization
fig = go.Figure()

fig.add_trace(go.Scatter3d(
    x=orbit_df["X_KM"],
    y=orbit_df["Y_KM"],
    z=orbit_df["Z_KM"],
    mode="lines+markers",
    marker=dict(size=2),
    line=dict(width=4),
    name="ISS Orbit"
))

# Add Earth at the center
fig.add_trace(go.Scatter3d(
    x=[0],
    y=[0],
    z=[0],
    mode="markers",
    marker=dict(
        size=15,
        color="royalblue",
        symbol="circle"
    ),
    name="Earth (center)"
))

fig.update_layout(
    title="ISS - 24 Hour Orbit Visualization",
    scene=dict(
        xaxis_title="X (km)",
        yaxis_title="Y (km)",
        zaxis_title="Z (km)",
        aspectmode="data"
    ),
    template="plotly_dark"
)

fig.write_html("iss_orbit.html")
print("3D orbit visualization saved as iss_orbit.html")
