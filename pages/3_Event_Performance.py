import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Event Performance", layout="wide")

st.title("Event Performance Analysis")

# -----------------------------
# Load Data
# -----------------------------

data = load_data()

events = data["events"]
tickets = data["tickets"]
registrations = data["registrations"]
engagement = data["engagement"]

# -----------------------------
# Merge Data
# -----------------------------

reg_count = registrations.groupby("event_id").size().reset_index(name="Registrations")

revenue = tickets.groupby("event_id")["price"].sum().reset_index(name="Revenue")

feedback = engagement.groupby("event_id")["feedback_score"].mean().reset_index(name="Feedback")

performance = events.merge(reg_count,on="event_id",how="left")
performance = performance.merge(revenue,on="event_id",how="left")
performance = performance.merge(feedback,on="event_id",how="left")

performance = performance.fillna(0)

performance["Performance Score"] = (
    performance["Registrations"]*0.4 +
    performance["Revenue"]/1000*0.4 +
    performance["Feedback"]*20
)

# -----------------------------
# KPI Cards
# -----------------------------

c1,c2,c3,c4 = st.columns(4)

c1.metric("Events",len(performance))

c2.metric("Best Score",
          round(performance["Performance Score"].max(),1))

c3.metric("Total Revenue",
          f"₹{int(performance['Revenue'].sum()):,}")

c4.metric("Avg Feedback",
          round(performance["Feedback"].mean(),2))

st.divider()

# -----------------------------
# Top Performing Events
# -----------------------------

top = performance.sort_values(
    "Performance Score",
    ascending=False
).head(10)

fig = px.bar(
    top,
    x="event_name",
    y="Performance Score",
    color="Performance Score",
    title="Top Performing Events"
)

st.plotly_chart(fig,width="stretch")

# -----------------------------
# Revenue vs Registrations
# -----------------------------

fig2 = px.scatter(
    performance,
    x="Registrations",
    y="Revenue",
    size="Performance Score",
    hover_name="event_name",
    color="category",
    title="Revenue vs Registrations"
)

st.plotly_chart(fig2,width="stretch")

# -----------------------------
# Feedback by Category
# -----------------------------

feedback_chart = (
    performance.groupby("category")["Feedback"]
    .mean()
    .reset_index()
)

fig3 = px.bar(
    feedback_chart,
    x="category",
    y="Feedback",
    color="Feedback",
    title="Average Feedback by Category"
)

st.plotly_chart(fig3,width="stretch")

# -----------------------------
# Event Table
# -----------------------------

st.subheader("📋 Event Performance Table")

st.dataframe(
    performance.sort_values(
        "Performance Score",
        ascending=False
    ),
    width="stretch"
)