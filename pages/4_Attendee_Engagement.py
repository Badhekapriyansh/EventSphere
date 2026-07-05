import streamlit as st
import plotly.express as px
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Attendee Engagement", layout="wide")

st.title("Attendee Engagement")

# Load Data
data = load_data()

engagement = data["engagement"]
attendees = data["attendees"]
events = data["events"]

# Merge Data
df = engagement.merge(attendees, on="attendee_id")
df = df.merge(events, on="event_id")

# ======================
# KPI Cards
# ======================

total_attendees = df["attendee_id"].nunique()
avg_feedback = round(df["feedback_score"].mean(), 2)
avg_sessions = round(df["sessions_attended"].mean(), 2)
checkins = (df["check_in"] == "Yes").sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Attendees", total_attendees)
c2.metric("Avg Feedback", avg_feedback)
c3.metric("Avg Sessions", avg_sessions)
c4.metric("Check-ins", checkins)

st.divider()

# ======================
# Feedback Distribution
# ======================

col1, col2 = st.columns(2)

with col1:

    feedback = (
        df.groupby("feedback_score")
        .size()
        .reset_index(name="Count")
    )

    fig = px.bar(
        feedback,
        x="feedback_score",
        y="Count",
        color="Count",
        title="Feedback Ratings"
    )

    st.plotly_chart(fig, width="stretch")

with col2:

    sessions = (
        df.groupby("sessions_attended")
        .size()
        .reset_index(name="Count")
    )

    fig2 = px.line(
        sessions,
        x="sessions_attended",
        y="Count",
        markers=True,
        title="Sessions Attended"
    )

    st.plotly_chart(fig2, width="stretch")

st.divider()

# ======================
# Check-in Status
# ======================

check = (
    df.groupby("check_in")
    .size()
    .reset_index(name="Count")
)

fig3 = px.pie(
    check,
    names="check_in",
    values="Count",
    hole=0.45,
    title="Check-in Status"
)

st.plotly_chart(fig3, width="stretch")

st.divider()

st.subheader("Engagement Records")

st.dataframe(df, width="stretch")