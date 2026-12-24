
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="TV Show Analysis Dashboard",
    page_icon="📺",
    layout="wide"
)

# Load datasets and model
@st.cache_data
def load_data():
    shows = pd.read_csv("datasets/cleaned_tv_shows.csv")
    reviews = pd.read_csv("datasets/prepared_tv_show_reviews.csv")
    return shows, reviews

@st.cache_resource
def load_model():
    return joblib.load("models/sentiment_model.pkl")

shows, reviews = load_data()
model = load_model()

# Dashboard heading
st.title("📺 AI-Based TV Show Analysis")
st.write(
    "Explore TV show ratings, streaming platforms, "
    "audience reviews and sentiment predictions."
)

st.divider()

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard Overview",
        "TV Show Explorer",
        "Sentiment Analysis",
        "Platform Analysis"
    ]
)

# Dashboard Overview
if page == "Dashboard Overview":

    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total TV Shows", len(shows))
    col2.metric("Rated TV Shows", shows["IMDb"].notna().sum())
    col3.metric("Audience Reviews", len(reviews))

    st.subheader("Top 10 Highest-Rated TV Shows")

    top_shows = shows.dropna(subset=["IMDb"]).nlargest(10, "IMDb")

    st.dataframe(
        top_shows[["Title", "Year", "IMDb", "Age"]],
        use_container_width=True
    )

    st.subheader("IMDb Rating Distribution")

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.hist(shows["IMDb"].dropna(), bins=15)
    ax.set_xlabel("IMDb Rating")
    ax.set_ylabel("Number of TV Shows")
    ax.set_title("Distribution of IMDb Ratings")

    st.pyplot(fig)
    plt.close(fig)

# TV Show Explorer
elif page == "TV Show Explorer":

    st.header("TV Show Explorer")

    search = st.text_input("Search for a TV show")

    filtered = shows[
        shows["Title"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

    st.dataframe(
        filtered[["Title", "Year", "Age", "IMDb", "Rotten Tomatoes"]],
        use_container_width=True
    )

    st.write("Matching TV Shows:", len(filtered))

# Sentiment Analysis
elif page == "Sentiment Analysis":

    st.header("Audience Sentiment Analysis")

    st.write("Enter a review to predict its sentiment.")

    review_text = st.text_area(
        "Enter your TV show review",
        placeholder="Type your review here..."
    )

    if st.button("Analyze Sentiment"):

        if review_text.strip():

            prediction = model.predict([review_text])[0]

            st.subheader("Prediction")

            if prediction == "Positive":
                st.success("Positive Sentiment 😊")
            elif prediction == "Negative":
                st.error("Negative Sentiment 😞")
            else:
                st.info("Neutral Sentiment 😐")

        else:
            st.warning("Please enter a review first.")

    st.divider()

    st.subheader("Existing Audience Reviews")

    selected_show = st.selectbox(
        "Select a TV Show",
        sorted(reviews["Title"].dropna().unique())
    )

    show_reviews = reviews[
        reviews["Title"] == selected_show
    ]

    st.write("Reviews available:", len(show_reviews))

    st.dataframe(
        show_reviews[
            ["Rating", "Sentiment", "Review_Summary"]
        ],
        use_container_width=True
    )

# Platform Analysis
elif page == "Platform Analysis":

    st.header("Streaming Platform Analysis")

    platforms = ["Netflix", "Hulu", "Prime Video", "Disney+"]

    platform_counts = shows[platforms].sum().sort_values(
        ascending=False
    )

    st.subheader("TV Shows Available on Each Platform")

    st.bar_chart(platform_counts)

    st.subheader("Average IMDb Ratings by Platform")

    average_ratings = {}

    for platform in platforms:
        available = shows[shows[platform] == 1]
        average_ratings[platform] = available["IMDb"].mean()

    rating_df = pd.DataFrame(
        average_ratings.items(),
        columns=["Platform", "Average IMDb Rating"]
    )

    st.dataframe(rating_df, use_container_width=True)

    st.bar_chart(
        rating_df.set_index("Platform")
    )

st.divider()

st.caption(
    "Final AI & ML Project | TV Show Analysis "
    "and Audience Sentiment Prediction"
)
