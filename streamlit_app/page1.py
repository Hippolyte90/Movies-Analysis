import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import os
from utils import load_parquet_data

# Define the output folder
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"

st.title("🎬 General Analysis of Movies and Reviews")

# Cache function to load parquet files
# @st.cache_data
# def load_parquet_data(file_name):
#     file_path = OUTPUT_DIR / file_name
#     return pd.read_parquet(file_path)

# Loading data
genre_df = load_parquet_data("gender_df.parquet")
#genre_rating_stats = load_parquet_data("genre_rating_stats.parquet")
#st.write(genre_rating_stats.head(10))
movies_by_year = load_parquet_data("movies_by_year.parquet")
top_movies = load_parquet_data("top_movies_by_ratings.parquet")
ratings_df = load_parquet_data("ratings.parquet")

# Chart 1: Top 10 Genres by Number of Films
fig_genre = px.bar(
    genre_df,
    x="count",
    y="gender",
    title="Top 10 genres by number of movies",
    labels={"genre": "Genre", "count": "Number of Movies"},
    color="count",
    color_continuous_scale="viridis",
    orientation='h'
)
fig_genre.update_layout(
    yaxis={'categoryorder': 'total ascending'},
    height=350
)

# # Chart 2: Top 10 genres by number of reviews and average rating
# top10_genre_stats = genre_rating_stats.sort_values("rating_count", ascending=False).head(10)
# fig_genre_rating = px.bar(
#     top10_genre_stats,
#     x="rating_count",
#     y="genre",
#     orientation="h",
#     color="avg_rating",
#     color_continuous_scale="viridis",
#     title="Top 10 genres by number of reviews and average rating",
#     labels={"genre": "Genre", "rating_count": "Number of Rating", "avg_rating": "Average Rate"}
# )
# fig_genre_rating.update_layout(
#     yaxis={'categoryorder': 'total ascending'},
#     height=350
# )


#Chart 3: Top 10 users by number of reviews
ratings_per_user = ratings_df['userId'].value_counts().reset_index()
ratings_per_user.columns = ['userId', 'rating_count']
top_users = ratings_per_user.head(10)
fig_users = px.bar(
    top_users,
    x="rating_count",
    y=top_users["userId"].astype(str),
    orientation="h",
    title="Top 10 users by number of reviews",
    labels={"userId": "User", "rating_count": "Number of Ratings"},
    color="rating_count",
    color_continuous_scale="viridis"
)
fig_users.update_layout(
    yaxis={'categoryorder': 'total ascending'},
    height=350
)

# Chart 4: Top 20 Movies by Number of Ratings
fig_top_movies = px.bar(
    top_movies.sort_values("rating_count", ascending=True),
    x="rating_count",
    y="title",
    color="avg_rating",
    orientation="h",
    title="Top 20 movies by number of ratings",
    labels={"title": "Movie Title", "rating_count": "Number of ratings", "avg_rating": "Average Rate"},
    color_continuous_scale="viridis"
)
fig_top_movies.update_layout(
    yaxis={'categoryorder': 'total ascending'},
    height=700
)

# Figure 5: Number of movies per year
fig_by_year = px.bar(
    movies_by_year,
    x="year",
    y="movie_count",
    title="Total number of movies per year (based on the title)",
    labels={"year": "Year", "movie_count": "Number of movies"},
)
fig_by_year.update_layout(
    xaxis_title="Year",
    yaxis_title="Nombre de films",
    height=500
)

# Mise en page Streamlit
col1, col2 = st.columns([1, 2])

with col1:
    st.plotly_chart(fig_genre, use_container_width=True)
    st.plotly_chart(fig_users, use_container_width=True)
    #st.plotly_chart(fig_users, use_container_width=True)

with col2:
    st.plotly_chart(fig_top_movies, use_container_width=True)

st.divider()

st.plotly_chart(fig_by_year, use_container_width=True)
