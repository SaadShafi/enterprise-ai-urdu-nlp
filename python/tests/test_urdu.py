from fastapi.testclient import TestClient
from pydantic import SecretStr

from urdunlp.adapters.api.app import create_app
from urdunlp.config import Settings
from urdunlp.text.classifier import trained_models
from urdunlp.text.normalize import detect_script, normalize_roman, normalize_urdu
from urdunlp.text.transliterate import transliterate, transliterate_word

TOKEN = "u" * 40


def test_script_detection() -> None:
    assert detect_script("میرا کارڈ گم ہو گیا") == "urdu"
    assert detect_script("mera card band kar do") == "roman_urdu"
    assert detect_script("please block my card") == "english"
    assert detect_script("1234 !!") == "unknown"


def test_urdu_normalization() -> None:
    # Arabic yeh/kaf -> Urdu, diacritics and tatweel removed, Urdu digits -> ASCII
    assert normalize_urdu("كيا\u064e ہــے ۱۲۳") == "کیا ہے 123"


def test_roman_normalization() -> None:
    assert normalize_roman("Bht ACHAAAA service nai thi") == "bohat achaa service nahi thi"


def test_transliteration() -> None:
    assert transliterate("mera card band kar do") == "میرا کارڈ بند کر دو"
    assert transliterate_word("khan") == "خن"
    assert transliterate_word("sab") == "سب"


def test_models_learn_corpus() -> None:
    models = trained_models()
    assert models.report["intent_cv_accuracy"] > 0.6
    preds = models.predict(normalize_roman("mera card chori ho gaya block karo"))
    assert preds["intent"][0] == "card_block"


def test_api() -> None:
    client = TestClient(create_app(Settings(environment="test", service_token=SecretStr(TOKEN))))
    h = {"X-Service-Token": TOKEN}
    body = client.post(
        "/v1/text/analyze", json={"text": "service bohat buri hai"}, headers=h
    ).json()
    assert body["script"] == "roman_urdu"
    assert body["urdu_script"]
    assert body["sentiment"]["label"] == "negative"
    urdu = client.post("/v1/text/analyze", json={"text": "میرا بیلنس کتنا ہے"}, headers=h).json()
    assert urdu["script"] == "urdu" and urdu["urdu_script"] is None
    assert urdu["intent"]["label"] == "balance"
    assert client.get("/v1/text/model-report", headers=h).json()["training_examples"] > 50
