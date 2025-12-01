import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="Food Delivery Sentiment Dashboard", layout="wide")

# -----------------------------------------
# SAMPLE DATA (TO REMOVE EMPTY DASHBOARD)
# -----------------------------------------
data = [
    [1764579765867, "Zomato", "Dominos", 2, "Delivery was very late and pizza was cold.", "Neutral", 0.0, "2025-12-01 07:50"],
    [176457575736148, "Swiggy", "Pizza Max", 4, "Tasty but delivery was late", "Neutral", 0.1, "2025-12-01 07:55"],
    [1764575248654, "Zomato", "Burger Hub", 5, "Amazing food and fast delivery!", "Positive", 0.95, "2025-12-01 08:00"],
    [1764579306302, "Swiggy", "Dominos", 4, "Great pizza but late delivery", "Positive", 0.72, "2025-12-01 08:05"],
    [1764579881786, "Zomato", "Wok Express", 4, "Great noodles and fast delivery.", "Positive", 0.82, "2025-12-01 08:10"],
    [1764579846878, "Swiggy", "Bikanervala", 3, "Food was tasty but packaging was messy.", "Negative", -0.45, "2025-12-01 08:30"],
    [1764579747345, "Zomato", "McDonalds", 5, "Fast delivery and super fresh fries!", "Positive", 0.9, "2025-12-01 08:40"],
    [1764579774161, "Zomato", "Behrouz Biryani", 5, "Rich flavors and perfect spicy biryani!", "Positive", 0.85, "2025-12-01 08:50"],
    [1764579897557, "Swiggy", "Natural Ice Cream", 5, "Fresh fruity flavors, absolutely amazing!", "Positive", 0.88, "2025-12-01 09:00"],
    [1764579898239, "Zomato", "Wow Momo", 3, "Momos were ok, but delivery took too long", "Neutral", 0.1, "2025-12-01 09:05"],
]

df = pd.DataFrame(data, columns=[
    "id", "platform", "restaurant", "rating", "review_text",
    "sentiment_label", "sentiment_score", "created_at"
])

df["created_at"] = pd.to_datetime(df["created_at"])


# -----------------------------------------
# SIDEBAR: THEME + FILTERS
# -----------------------------------------
with st.sidebar:
    st.header("Theme")
    theme_choice = st.radio("Select Theme", ["Dark", "Light"])

    if theme_choice == "Dark":
        st.markdown("""
            <style>
            body { background-color: #111827; color: white; }
            </style>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <style>
            body { background-color: white; color: black; }
            </style>
        """, unsafe_allow_html=True)

    st.header("Filters")
    platform_filter = st.selectbox("Platform", ["All"] + sorted(df["platform"].unique()))
    restaurant_filter = st.selectbox("Restaurant", ["All"] + sorted(df["restaurant"].unique()))


# APPLY FILTERS
filtered_df = df.copy()

if platform_filter != "All":
    filtered_df = filtered_df[filtered_df["platform"] == platform_filter]

if restaurant_filter != "All":
    filtered_df = filtered_df[filtered_df["restaurant"] == restaurant_filter]


# -----------------------------------------
# TOP METRICS
# -----------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Reviews", len(filtered_df))
col2.metric("Positive", (filtered_df["sentiment_label"] == "Positive").sum())
col3.metric("Neutral", (filtered_df["sentiment_label"] == "Neutral").sum())
col4.metric("Negative", (filtered_df["sentiment_label"] == "Negative").sum())


# -----------------------------------------
# SENTIMENT DISTRIBUTION (PIE CHART)
# -----------------------------------------
st.subheader("📊 Sentiment Distribution")

pie = px.pie(
    filtered_df,
    names="sentiment_label",
    hole=0.5,
    color="sentiment_label",
    color_discrete_map={
        "Positive": "#ffb6c1",
        "Neutral": "#87CEFA",
        "Negative": "#1E90FF"
    }
)

st.plotly_chart(pie, use_container_width=True)


# -----------------------------------------
# LIVE SENTIMENT TREND (LINE CHART)
# -----------------------------------------
st.subheader("📈 Live Sentiment Trend")

line = px.line(
    filtered_df,
    x="created_at",
    y="sentiment_score",
    color="sentiment_label",
    markers=True
)

st.plotly_chart(line, use_container_width=True)


# -----------------------------------------
# RESTAURANT-WISE SENTIMENT SCORE (SCATTER)
# -----------------------------------------
st.subheader("🏙️ Restaurant-wise Sentiment Score (Line Graph)")

# FIX NEGATIVE SIZES (Plotly error fix)
filtered_df["bubble_size"] = filtered_df["sentiment_score"].abs() * 40

scatter = px.scatter(
    filtered_df,
    x="restaurant",
    y="sentiment_score",
    color="restaurant",
    size="bubble_size",
    hover_data=["sentiment_label", "sentiment_score"]
)

st.plotly_chart(scatter, use_container_width=True)


# -----------------------------------------
# ALL REVIEWS TABLE
# -----------------------------------------
st.subheader("📄 All Reviews Data")
st.dataframe(filtered_df, use_container_width=True)
