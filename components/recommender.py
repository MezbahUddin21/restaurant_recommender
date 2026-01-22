import re
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import linear_kernel
from components.filters import apply_filters


def recommend_by_query(df, pipe, X, query, city, min_rating, min_reviews, topk):
    filtered = apply_filters(df, city, min_rating, min_reviews)
    if filtered.empty:
        return filtered

    X_f = X[filtered.index.values]

    # IMPORTANT: must be DataFrame because of TextSelector
    q_vec = pipe.transform(pd.DataFrame({"agg_text": [query]}))

    scores = linear_kernel(q_vec, X_f).ravel()
    filtered = filtered.copy()
    filtered["score"] = scores

    return filtered.sort_values("score", ascending=False).head(topk)


def recommend_similar(df, pipe, X, restaurant, city, topk):
    mask = df["restaurant"].str.contains(
        re.escape(restaurant), case=False, na=False
    )

    idx = mask.idxmax()
    base_vec = X[idx]

    scores = linear_kernel(base_vec, X).ravel()
    df["score"] = scores

    if city != "All":
        df = df[df["city"].str.lower() == city.lower()]

    return df.sort_values("score", ascending=False).iloc[1 : topk + 1]
