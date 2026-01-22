import streamlit as st


def sidebar_filters(df):
    st.sidebar.header("Filters")

    cities = ["All"] + sorted(df["city"].unique())
    city = st.sidebar.selectbox("City", cities)

    min_rating = st.sidebar.slider("Min rating", 0.0, 5.0, 3.5, 0.5)
    min_reviews = st.sidebar.slider(
        "Min reviews", 0, int(df["n_reviews"].max()), 5
    )

    topk = st.sidebar.slider("Results", 5, 30, 10)
    return city, min_rating, min_reviews, topk
