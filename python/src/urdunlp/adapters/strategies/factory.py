"""Chooses the model strategy served by /v1/predict."""

from urdunlp.adapters.strategies.baseline import BaselineStrategy
from urdunlp.domain.ports import ModelStrategy


def build_strategy() -> ModelStrategy:
    return BaselineStrategy()
