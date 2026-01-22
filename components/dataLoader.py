import re
import pandas as pd
import numpy as np
import streamlit as st


@st.cache_data(show_spinner=False)
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_excel(path, sheet_name=0)
    df.columns = [c.strip().lower() for c in df.columns]

    text_col = None
    for c in ["preprocessed_text", "text", "review_text"]:
        if c in df.columns:
            text_col = c
            break

    if text_col is None:
        df["text"] = df.astype(str).agg(" ".join, axis=1)
        text_col = "text"

    if "restaurant" not in df.columns:
        for c in df.columns:
            if "restaurant" in c:
                df.rename(columns={c: "restaurant"}, inplace=True)
                break

    if "restaurant" not in df.columns:
        raise ValueError("Restaurant column not found")

    if "city" not in df.columns:
        df["city"] = "Unknown"

    rating_col = None
    for c in ["ratings_int", "rating", "ratings", "stars"]:
        if c in df.columns:
            rating_col = c
            break

    def clean(s):
        s = str(s)
        s = re.sub(r"\s+", " ", s)
        return s.strip()

    df[text_col] = df[text_col].fillna("").map(clean)

    grouped = (
        df.groupby(["restaurant", "city"], dropna=False)
        .agg(
            agg_text=(text_col, " ".join),
            avg_rating=(rating_col, "mean") if rating_col else ("restaurant", "size"),
            n_reviews=(text_col, "size"),
        )
        .reset_index()
    )

    if rating_col:
        grouped["avg_rating"] = grouped["avg_rating"].astype(float).round(2)
    else:
        grouped["avg_rating"] = np.nan

    return grouped
