import streamlit as st
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="AI Insights", layout="wide")

st.title("🤖 AI Insights")
st.markdown("Automatically generated insights based on event data.")

# -------------------------
# Load Data
# -------------------------

data = load_data()

events = data["events"]
tickets = data["tickets"]
registrations = data["registrations"]
engagement = data["engagement"]

# -------------------------
# Analysis
# -------------------------

category_reg = registrations.merge(events, on="event_id")

category_count = (
    category_reg.groupby("category")
    .size()
    .sort_values(ascending=False)
)

best_category = category_count.idxmax()
worst_category = category_count.idxmin()

total_revenue = tickets["price"].sum()
average_feedback = engagement["feedback_score"].mean()
average_sessions = engagement["sessions_attended"].mean()

top_event = (
    registrations.groupby("event_id")
    .size()
    .sort_values(ascending=False)
    .index[0]
)

event_name = events.loc[
    events["event_id"] == top_event,
    "event_name"
].values[0]

# -------------------------
# KPI Cards
# -------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("Best Category", best_category)
c2.metric("Lowest Category", worst_category)
c3.metric("Revenue", f"₹{total_revenue:,}")
c4.metric("Avg Feedback", round(average_feedback, 2))

st.divider()

# -------------------------
# AI Recommendations
# -------------------------

st.subheader("AI Recommendations")

st.success(f"""
**Recommendation 1**

Focus more on **{best_category}** events because they have the highest registrations.
""")

st.info(f"""
**Recommendation 2**

Increase marketing efforts for **{worst_category}** events to improve participation.
""")

st.warning(f"""
**Recommendation 3**

Average attendee engagement is **{average_sessions:.2f} sessions per attendee**.
Consider adding more interactive activities.
""")

st.success(f"""
**Recommendation 4**

The highest-performing event is **{event_name}**.
Study its marketing strategy and audience engagement for future events.
""")

st.info(f"""
**Recommendation 5**

Current average feedback is **{average_feedback:.2f}/5**.
Improving speaker quality and networking opportunities could increase attendee satisfaction.
""")

st.divider()

# -------------------------
# Executive Summary
# -------------------------

st.subheader("Executive Summary")

st.markdown(f"""
### Event Analytics Summary

- Total Revenue: **₹{total_revenue:,}**
- Best Performing Category: **{best_category}**
- Lowest Performing Category: **{worst_category}**
- Average Feedback Score: **{average_feedback:.2f}/5**
- Highest Performing Event: **{event_name}**

### Suggested Actions

- Invest more in successful event categories.
- Improve promotion for low-performing events.
- Enhance attendee engagement activities.
- Increase VIP ticket offerings.
- Continue collecting attendee feedback after every event.
""")