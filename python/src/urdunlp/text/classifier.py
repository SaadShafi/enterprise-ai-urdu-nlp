"""Character n-gram classifiers for sentiment and intent."""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from typing import Any

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline

from urdunlp.data.corpus import CORPUS
from urdunlp.text.normalize import normalize


def _pipeline() -> Any:
    return make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True, min_df=1),
        LogisticRegression(max_iter=2_000, C=8.0, class_weight="balanced"),
    )


@dataclass
class TextModels:
    sentiment: Any = field(default_factory=_pipeline)
    intent: Any = field(default_factory=_pipeline)
    report: dict[str, float] = field(default_factory=dict)

    @classmethod
    def train(cls, corpus: list[tuple[str, str, str]] = CORPUS) -> TextModels:
        texts = [normalize(t)[1] for t, _, _ in corpus]
        sentiments = [s for _, s, _ in corpus]
        intents = [i for _, _, i in corpus]
        models = cls()
        cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=0)
        models.report = {
            "sentiment_cv_accuracy": round(
                float(np.mean(cross_val_score(_pipeline(), texts, sentiments, cv=cv))), 3
            ),
            "intent_cv_accuracy": round(
                float(np.mean(cross_val_score(_pipeline(), texts, intents, cv=cv))), 3
            ),
            "training_examples": len(corpus),
        }
        models.sentiment.fit(texts, sentiments)
        models.intent.fit(texts, intents)
        return models

    def predict(self, normalized_text: str) -> dict[str, tuple[str, float]]:
        out = {}
        for name, model in (("sentiment", self.sentiment), ("intent", self.intent)):
            proba = model.predict_proba([normalized_text])[0]
            best = int(np.argmax(proba))
            out[name] = (str(model.classes_[best]), round(float(proba[best]), 3))
        return out


@lru_cache(maxsize=1)
def trained_models() -> TextModels:
    return TextModels.train()
