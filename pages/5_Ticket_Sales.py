import streamlit as st
import plotly.express as px
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Ticket Sales", layout="wide")

st.title("Ticket Sales Analytics")

# Load Data
data = load_data()

tickets = data["tickets"]
events = data["events"]

# Merge data
df = tickets.merge(events, on="event_id")

# ======================
# KPI Cards
# ======================

total_revenue = df["price"].sum()
tickets_sold = len(df)
avg_ticket_price = round(df["price"].mean(), 2)
vip_tickets = len(df[df["ticket_type"] == "VIP"])

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{total_revenue:,}")
c2.metric("Tickets Sold", tickets_sold)
c3.metric("Avg Ticket Price", f"₹{avg_ticket_price}")
c4.metric("VIP Tickets", vip_tickets)

st.divider()

# ======================
# Revenue by Category
# ======================

category = (
    df.groupby("category")["price"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    category,
    x="category",
    y="price",
    color="price",
    title="Revenue by Category"
)

st.plotly_chart(fig1, width="stretch")

# ======================
# Ticket Type Distribution
# ======================

col1, col2 = st.columns(2)

with col1:

    ticket = (
        df.groupby("ticket_type")
        .size()
        .reset_index(name="Count")
    )

    fig2 = px.pie(
        ticket,
        names="ticket_type",
        values="Count",
        hole=0.45,
        title="Ticket Type Distribution"
    )

    st.plotly_chart(fig2, width="stretch")

with col2:

    revenue = (
        df.groupby("event_name")["price"]
        .sum()
        .reset_index()
        .sort_values(by="price", ascending=False)
        .head(10)
    )

    fig3 = px.bar(
        revenue,
        x="event_name",
        y="price",
        color="price",
        title="Top 10 Revenue Generating Events"
    )

    st.plotly_chart(fig3, width="stretch")

st.divider()

st.subheader("Ticket Dataset")

st.dataframe(df, width="stretch")