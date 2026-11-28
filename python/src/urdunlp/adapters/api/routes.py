"""Text analysis endpoints."""

from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field

from urdunlp.text.classifier import trained_models
from urdunlp.text.normalize import normalize
from urdunlp.text.transliterate import transliterate


class TextIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    text: str = Field(min_length=1, max_length=2_000)


class Label(BaseModel):
    label: str
    confidence: float


class AnalysisOut(BaseModel):
    script: str
    normalized: str
    urdu_script: str | None
    sentiment: Label
    intent: Label


def build_router() -> APIRouter:
    router = APIRouter(prefix="/v1/text")

    @router.post("/analyze", response_model=AnalysisOut)
    def analyze(body: TextIn) -> AnalysisOut:
        script, normalized = normalize(body.text)
        preds = trained_models().predict(normalized)
        return AnalysisOut(
            script=script,
            normalized=normalized,
            urdu_script=transliterate(normalized) if script == "roman_urdu" else None,
            sentiment=Label(label=preds["sentiment"][0], confidence=preds["sentiment"][1]),
            intent=Label(label=preds["intent"][0], confidence=preds["intent"][1]),
        )

    @router.get("/model-report")
    def report() -> dict[str, float]:
        return trained_models().report

    return router
