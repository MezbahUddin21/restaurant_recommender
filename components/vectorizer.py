import streamlit as st
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.base import BaseEstimator, TransformerMixin


class TextSelector(BaseEstimator, TransformerMixin):
    def __init__(self, key):
        self.key = key

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return X[self.key].values


@st.cache_resource(show_spinner=False)
def build_vectorizer(df):
    pipe = Pipeline([
        ("selector", TextSelector("agg_text")),
        ("tfidf", TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )),
    ])

    X = pipe.fit_transform(df)
    return pipe, X
