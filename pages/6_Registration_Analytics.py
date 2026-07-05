import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Registration Analytics", layout="wide")

st.title("Registration Analytics")

# Load Data
data = load_data()

events = data["events"]
registrations = data["registrations"]

# Merge registrations with event details
df = registrations.merge(events, on="event_id")

# ======================
# KPI Cards
# ======================

total_registrations = len(df)
total_events = df["event_name"].nunique()
avg_registration = round(total_registrations / total_events, 2)

col1, col2, col3 = st.columns(3)

col1.metric("Total Registrations", total_registrations)
col2.metric("Events", total_events)
col3.metric("Avg Registrations/Event", avg_registration)

st.divider()

# ======================
# Registrations by Event
# ======================

event_reg = (
    df.groupby("event_name")
    .size()
    .reset_index(name="Registrations")
    .sort_values(by="Registrations", ascending=False)
)

fig1 = px.bar(
    event_reg,
    x="event_name",
    y="Registrations",
    color="Registrations",
    title="Registrations by Event"
)

st.plotly_chart(fig1, width="stretch")

# ======================
# Registrations by Category
# ======================

col1, col2 = st.columns(2)

with col1:

    cat = (
        df.groupby("category")
        .size()
        .reset_index(name="Count")
    )

    fig2 = px.pie(
        cat,
        names="category",
        values="Count",
        hole=0.45,
        title="Registrations by Category"
    )

    st.plotly_chart(fig2, width="stretch")

with col2:

    venue = (
        df.groupby("venue")
        .size()
        .reset_index(name="Registrations")
        .sort_values(by="Registrations", ascending=False)
        .head(10)
    )

    fig3 = px.bar(
        venue,
        x="venue",
        y="Registrations",
        color="Registrations",
        title="Top 10 Venues"
    )

    st.plotly_chart(fig3, width="stretch")

st.divider()

# ======================
# Registration Table
# ======================

st.subheader("Registration Records")

st.dataframe(df, width="stretch")