def apply_filters(df, city, min_rating, min_reviews):
    out = df.copy()

    if city != "All":
        out = out[out["city"].str.lower() == city.lower()]

    out = out[
        (out["avg_rating"].fillna(0) >= min_rating)
        & (out["n_reviews"] >= min_reviews)
    ]

    return out.reset_index(drop=True)
