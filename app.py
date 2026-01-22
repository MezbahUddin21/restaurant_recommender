import os
import streamlit as st

from components.dataLoader import load_data
from components.vectorizer import build_vectorizer
from components.recommender import recommend_by_query, recommend_similar
from components.ui import sidebar_filters

st.set_page_config(
    page_title="Foodpanda Restaurant Recommender (BD)",
    layout="wide",
    menu_items={"About": None}
)

st.title("🍽️ Restaurant Recommender (Bangladesh)")

uploaded = st.file_uploader("Upload Excel file", type="xlsx")
data_path = uploaded if uploaded else os.getenv("DATA", "dataset.xlsx")

df = load_data(data_path)
pipe, X = build_vectorizer(df)

city, min_rating, min_reviews, topk = sidebar_filters(df)

tab1, tab2 = st.tabs(["Search by food", "Similar restaurant"])

with tab1:
    query = st.text_input("What are you craving?")
    if st.button("Recommend"):
        recs = recommend_by_query(
            df, pipe, X, query, city, min_rating, min_reviews, topk
        )
        st.dataframe(recs)

with tab2:
    rest = st.text_input("Restaurant name")
    if st.button("Find similar"):
        recs = recommend_similar(df, pipe, X, rest, city, topk)
        st.dataframe(recs)





