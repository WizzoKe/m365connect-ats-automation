# app/learning.py
"""
Simple learning component:
- build_features: TF-IDF over candidate + job text
- train_model: logistic regression on labeled examples
- predict_fit: probability of fit for new pair

Intended for incremental improvement using recruiter feedback.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

@dataclass
class FitModel:
    vectorizer: TfidfVectorizer
    clf: LogisticRegression

def build_features(texts: List[str]) -> Tuple[TfidfVectorizer, any]:
    vec = TfidfVectorizer(
        ngram_range=(1,2),
        min_df=2,
        max_df=0.9,
        strip_accents="unicode"
    )
    X = vec.fit_transform(texts)
    return vec, X

def train_model(pairs: List[Tuple[str, str]], labels: List[int]) -> FitModel:
    """
    pairs: list of (candidate_text, job_text)
    labels: 1 for good fit, 0 for not fit
    """
    corpus = [f"{c} || {j}" for c, j in pairs]
    vec, X = build_features(corpus)
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X, labels)
    return FitModel(vec, clf)

def predict_fit(model: FitModel, candidate_text: str, job_text: str) -> float:
    x = model.vectorizer.transform([f"{candidate_text} || {job_text}"])
    proba = model.clf.predict_proba(x)[0,1]
    return float(proba)