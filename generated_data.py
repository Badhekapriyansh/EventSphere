import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# -------------------------
# Events
# -------------------------

categories = [
    "Technology",
    "Business",
    "Music",
    "Sports",
    "Workshop",
    "Education"
]

events = []

for i in range(1, 31):
    event_date = fake.date_between(start_date="-180d", end_date="+90d")

    events.append({
        "event_id": i,
        "event_name": fake.catch_phrase(),
        "category": random.choice(categories),
        "venue": fake.city(),
        "date": event_date,
        "capacity": random.randint(100, 1000)
    })

events_df = pd.DataFrame(events)

# -------------------------
# Attendees
# -------------------------

attendees = []

for i in range(1, 1001):
    attendees.append({
        "attendee_id": i,
        "name": fake.name(),
        "age": random.randint(18, 60),
        "city": fake.city()
    })

attendees_df = pd.DataFrame(attendees)

# -------------------------
# Registrations
# -------------------------

registrations = []

for i in range(1, 3001):
    event = random.randint(1, 30)

    registrations.append({
        "registration_id": i,
        "event_id": event,
        "attendee_id": random.randint(1, 1000),
        "registration_date": fake.date_between(start_date="-200d", end_date="today")
    })

registrations_df = pd.DataFrame(registrations)

# -------------------------
# Tickets
# -------------------------

tickets = []

for i in range(1, 3001):
    price = random.choice([499, 799, 999, 1499, 1999])

    tickets.append({
        "ticket_id": i,
        "event_id": random.randint(1, 30),
        "ticket_type": random.choice(
            ["Standard", "VIP", "Premium"]
        ),
        "price": price
    })

tickets_df = pd.DataFrame(tickets)

# -------------------------
# Engagement
# -------------------------

engagement = []

for i in range(1, 3001):
    engagement.append({

        "attendee_id": random.randint(1, 1000),

        "event_id": random.randint(1, 30),

        "sessions_attended": random.randint(1, 10),

        "feedback_score": random.randint(1, 5),

        "check_in": random.choice(
            ["Yes", "No"]
        )

    })

engagement_df = pd.DataFrame(engagement)

# -------------------------
# Save CSV
# -------------------------

events_df.to_csv("data/events.csv", index=False)

attendees_df.to_csv("data/attendees.csv", index=False)

registrations_df.to_csv("data/registrations.csv", index=False)

tickets_df.to_csv("data/tickets.csv", index=False)

engagement_df.to_csv("data/engagement.csv", index=False)

print("✅ All CSV files created successfully!")
#%%

#%%
