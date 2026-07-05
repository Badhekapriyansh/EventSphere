import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Dashboard", layout="wide")

st.title("EventSphere Dashboard")
st.markdown("Monitor registrations, revenue, engagement and event performance.")

# Load data
data = load_data()

events = data["events"]
attendees = data["attendees"]
registrations = data["registrations"]
tickets = data["tickets"]
engagement = data["engagement"]

# -------------------------
# KPI Cards
# -------------------------

total_events = len(events)
total_attendees = len(attendees)
total_registrations = len(registrations)
total_revenue = tickets["price"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Events", total_events)
c2.metric("Attendees", total_attendees)
c3.metric("Registrations", total_registrations)
c4.metric("Revenue", f"₹{total_revenue:,}")

st.divider()

# -------------------------
# Charts
# -------------------------

left, right = st.columns(2)

with left:

    category = (
        events.groupby("category")
        .size()
        .reset_index(name="Count")
    )

    fig = px.bar(
        category,
        x="category",
        y="Count",
        title="Events by Category",
        color="Count"
    )

    st.plotly_chart(fig, width="stretch")

with right:

    ticket = (
        tickets.groupby("ticket_type")
        .size()
        .reset_index(name="Count")
    )

    fig2 = px.pie(
        ticket,
        names="ticket_type",
        values="Count",
        hole=.45,
        title="Ticket Distribution"
    )

    st.plotly_chart(fig2, width="stretch")

st.divider()

# -------------------------
# Feedback Chart
# -------------------------

feedback = (
    engagement.groupby("feedback_score")
    .size()
    .reset_index(name="Votes")
)

fig3 = px.line(
    feedback,
    x="feedback_score",
    y="Votes",
    markers=True,
    title="Feedback Score Distribution"
)

st.plotly_chart(fig3, width="stretch")

st.divider()

st.subheader("Upcoming Events")

st.dataframe(
    events.head(10),
    width="stretch"
)