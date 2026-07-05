import streamlit as st
from utils.theme import apply_theme

apply_theme()

st.set_page_config(
    page_title="EventSphere",
    page_icon="assets/icon.png",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.logo(
    "assets/text.png",
    size="medium"

)

with st.sidebar:
    st.markdown("""
    <h1 style="
        text-align:center;
        font-size:34px;
        font-weight:800;
        background: linear-gradient(90deg,#2563EB,#7C3AED);
        -webkit-background-clip:text;
        -webkit-text-fill-color:transparent;
        margin-bottom:0px;">
        EventSphere
    </h1>

    <p style="
        text-align:center;
        color:#9CA3AF;
        font-size:13px;
        margin-top:-10px;">
        Event Analytics Platform
    </p>
    """, unsafe_allow_html=True)
st.title("EventSphere Analytics Platform")

st.markdown("""
Welcome to **EventSphere**, an interactive analytics platform for event organizers.

Use the **left sidebar** to navigate between different analytics pages.

### Features

- Dashboard
- Dataset Viewer
- Registration Analytics
- Ticket Sales
- Attendee Engagement
- Event Performance
- AI Insights
""")