import streamlit as st
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Settings", layout="wide")

st.title("Settings")

st.markdown("Customize your EventSphere experience.")

st.divider()

# -------------------------
# Dashboard Settings
# -------------------------

st.subheader("Dashboard Settings")

theme = st.selectbox(
    "Theme",
    ["Light", "Dark", "Auto"]
)

chart = st.selectbox(
    "Default Chart Type",
    ["Bar Chart", "Line Chart", "Pie Chart"]
)

refresh = st.slider(
    "Auto Refresh Interval (seconds)",
    10,
    300,
    60
)

st.divider()

# -------------------------
# Notification Settings
# -------------------------

st.subheader(" Notifications")

email = st.checkbox("Email Alerts", value=True)

report = st.checkbox("Weekly Analytics Report")

updates = st.checkbox("System Updates", value=True)

st.divider()

# -------------------------
# Organizer Information
# -------------------------

st.subheader("Organizer")

name = st.text_input("Organization Name", "EventSphere")

email = st.text_input("Email", "admin@eventsphere.com")

phone = st.text_input("Phone", "+91 XXXXX XXXXX")

st.divider()

# -------------------------
# Export Settings
# -------------------------

st.subheader("Export")

export = st.radio(
    "Preferred Format",
    ["CSV", "Excel", "PDF"]
)

st.button("Save Settings")

st.divider()

# -------------------------
# About
# -------------------------

st.subheader("About EventSphere")

st.info("""
**EventSphere Analytics Platform**

Version : 1.0

Developed using:

- Streamlit
- Pandas
- Plotly
- Python

This platform helps organizers analyze registrations, ticket sales,
attendee engagement and overall event performance.
""")