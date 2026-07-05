import streamlit as st
from utils.data_loader import load_data
from utils.theme import apply_theme

apply_theme()

st.set_page_config(page_title="Dataset", layout="wide")

st.title("Dataset Viewer")

data = load_data()

dataset = st.selectbox(
    "Select Dataset",
    [
        "events",
        "attendees",
        "registrations",
        "tickets",
        "engagement"
    ]
)

df = data[dataset]

st.subheader(f"{dataset.capitalize()} Dataset")

st.write(f"Rows: {df.shape[0]}")
st.write(f"Columns: {df.shape[1]}")

# Search
search = st.text_input("Search")

if search:
    mask = df.astype(str).apply(
        lambda x: x.str.contains(search, case=False)
    ).any(axis=1)

    filtered_df = df[mask]
else:
    filtered_df = df

st.dataframe(filtered_df, width="stretch")

st.download_button(
    "⬇ Download CSV",
    filtered_df.to_csv(index=False),
    file_name=f"{dataset}.csv",
    mime="text/csv"
)