import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Netflix Premium Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# Custom Netflix Theme
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: #E50914;
}

[data-testid="metric-container"] {
    background-color: #1F1F1F;
    border: 1px solid #E50914;
    padding: 15px;
    border-radius: 12px;
}

section[data-testid="stSidebar"] {
    background-color: #1F1F1F;
}

div[data-testid="stMetricValue"] {
    color: #E50914;
}

.stButton>button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
# 🎬 NETFLIX PREMIUM ANALYTICS DASHBOARD

### Interactive Data Visualization & Business Intelligence Dashboard

---
""")

# Upload File
uploaded_file = st.file_uploader(
    "📂 Upload Netflix Dataset (CSV)",
    type=["csv"]
)

if uploaded_file is not None:

    # Load Dataset
    df = pd.read_csv(uploaded_file)

    # Sidebar Filters
    st.sidebar.header("🔍 Dashboard Filters")

    selected_type = st.sidebar.multiselect(
        "Select Content Type",
        options=df["type"].dropna().unique(),
        default=df["type"].dropna().unique()
    )

    filtered_df = df[df["type"].isin(selected_type)]

    # Success Message
    st.success("✅ Dataset Uploaded Successfully!")

    # Dataset Preview
    st.subheader("📊 Dataset Preview")
    st.dataframe(filtered_df.head())

    # KPI Cards
    total_records = len(filtered_df)
    total_movies = len(filtered_df[filtered_df["type"] == "Movie"])
    total_tvshows = len(filtered_df[filtered_df["type"] == "TV Show"])

    col1, col2, col3 = st.columns(3)

    col1.metric("📁 Total Records", total_records)
    col2.metric("🎬 Movies", total_movies)
    col3.metric("📺 TV Shows", total_tvshows)

    st.divider()

    # Additional KPIs
    col4, col5 = st.columns(2)

    col4.metric(
        "🌍 Countries",
        filtered_df["country"].fillna("Unknown").nunique()
    )

    col5.metric(
        "⭐ Rating Categories",
        filtered_df["rating"].fillna("Unknown").nunique()
    )

    st.divider()

    # Movies vs TV Shows
    st.subheader("🎭 Movies vs TV Shows")

    fig1 = px.pie(
        filtered_df,
        names="type",
        title="Content Type Distribution"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Top Countries
    st.subheader("🌍 Top 10 Content Producing Countries")

    country_data = (
        filtered_df["country"]
        .fillna("Unknown")
        .value_counts()
        .head(10)
    )

    fig2 = px.bar(
        x=country_data.index,
        y=country_data.values,
        labels={
            "x": "Country",
            "y": "Number of Titles"
        },
        title="Top Countries"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Ratings Distribution
    st.subheader("⭐ Ratings Distribution")

    rating_data = (
        filtered_df["rating"]
        .fillna("Unknown")
        .value_counts()
    )

    fig3 = px.bar(
        x=rating_data.index,
        y=rating_data.values,
        labels={
            "x": "Rating",
            "y": "Count"
        },
        title="Ratings Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Release Year Trend
    st.subheader("📈 Content Release Trend")

    year_data = (
        filtered_df["release_year"]
        .value_counts()
        .sort_index()
    )

    fig4 = px.line(
        x=year_data.index,
        y=year_data.values,
        labels={
            "x": "Release Year",
            "y": "Number of Titles"
        },
        title="Netflix Content Release Trend"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # Genre Analysis
    st.subheader("🎭 Top 10 Genres")

    genre_data = (
        filtered_df["listed_in"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
        .value_counts()
        .head(10)
    )

    fig5 = px.bar(
        x=genre_data.index,
        y=genre_data.values,
        labels={
            "x": "Genre",
            "y": "Count"
        },
        title="Top Genres"
    )

    st.plotly_chart(fig5, use_container_width=True)

    # Full Dataset
    st.subheader("🗂 Full Dataset")
    st.dataframe(filtered_df)

    # Download Button
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Dataset",
        data=csv,
        file_name="filtered_netflix_data.csv",
        mime="text/csv"
    )

    # Footer
    st.markdown("---")
    st.markdown("""
### 👩‍💻 Developed By

**Anto Jeya Rosline Britta**

Synent Technologies – Data Science Internship Program

**Task 4: Netflix Premium Analytics Dashboard**
""")

else:
    st.info("⬆️ Please upload a Netflix CSV file to start exploring the dashboard.")