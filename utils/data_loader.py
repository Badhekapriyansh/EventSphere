import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    events = pd.read_csv("data/events.csv")
    attendees = pd.read_csv("data/attendees.csv")
    registrations = pd.read_csv("data/registrations.csv")
    tickets = pd.read_csv("data/tickets.csv")
    engagement = pd.read_csv("data/engagement.csv")

    return {
        "events": events,
        "attendees": attendees,
        "registrations": registrations,
        "tickets": tickets,
        "engagement": engagement
    }