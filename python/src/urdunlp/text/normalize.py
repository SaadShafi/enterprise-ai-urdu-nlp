# ruff: noqa: RUF003 - Urdu letters are intentional
"""Script detection and normalisation for Urdu and Roman Urdu."""

from __future__ import annotations

import re
import unicodedata

URDU_RANGE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")
DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u0654\u0655]")
TATWEEL = "\u0640"

ARABIC_TO_URDU = str.maketrans(
    {
        "\u064a": "\u06cc",  # ي -> ی
        "\u0649": "\u06cc",  # ى -> ی
        "\u0643": "\u06a9",  # ك -> ک
        "\u0647": "\u06c1",  # ه -> ہ
        "\u0629": "\u06c3",  # ة -> ۃ
    }
)
DIGITS = str.maketrans(
    "\u06f0\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7\u06f8\u06f9"
    "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669",
    "01234567890123456789",
)

ROMAN_VARIANTS: dict[str, str] = {
    "bht": "bohat",
    "bahut": "bohat",
    "bohot": "bohat",
    "buhat": "bohat",
    "bhot": "bohat",
    "nai": "nahi",
    "nhi": "nahi",
    "nahin": "nahi",
    "nahee": "nahi",
    "ni": "nahi",
    "acha": "acha",
    "achha": "acha",
    "accha": "acha",
    "achi": "achi",
    "achhi": "achi",
    "kia": "kya",
    "kiya": "kya",
    "kyaa": "kya",
    "hy": "hai",
    "he": "hai",
    "hain": "hain",
    "hay": "hai",
    "mera": "mera",
    "meraa": "mera",
    "mery": "mere",
    "meri": "meri",
    "plz": "please",
    "pls": "please",
    "shukriya": "shukriya",
    "shukria": "shukriya",
    "theek": "theek",
    "thik": "theek",
    "thek": "theek",
    "pesay": "paise",
    "paisay": "paise",
    "pese": "paise",
    "khata": "khata",
    "khaata": "khata",
    "acount": "account",
}
ROMAN_URDU_MARKERS = {
    "hai",
    "nahi",
    "kya",
    "mera",
    "meri",
    "mere",
    "bohat",
    "acha",
    "achi",
    "theek",
    "kar",
    "karo",
    "kr",
    "hain",
    "ho",
    "ka",
    "ki",
    "ke",
    "se",
    "ko",
    "paise",
    "khata",
    "shukriya",
    "bura",
    "kab",
    "kyun",
}


def detect_script(text: str) -> str:
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return "unknown"
    urdu = sum(1 for c in letters if URDU_RANGE.match(c))
    if urdu / len(letters) > 0.5:
        return "urdu"
    words = {_squash(w) for w in re.findall(r"[a-z]+", text.lower())}
    words = {ROMAN_VARIANTS.get(w, w) for w in words}
    return "roman_urdu" if words & ROMAN_URDU_MARKERS else "english"


def normalize_urdu(text: str) -> str:
    text = unicodedata.normalize("NFC", text).translate(ARABIC_TO_URDU).translate(DIGITS)
    text = DIACRITICS.sub("", text).replace(TATWEEL, "")
    return re.sub(r"\s+", " ", text).strip()


def _squash(word: str) -> str:
    """Collapse 3+ repeated letters ('bohaaaat' -> 'bohaat')."""
    return re.sub(r"(.)\1{2,}", r"\1\1", word)


def normalize_roman(text: str) -> str:
    words = re.findall(r"[a-z0-9]+|[^\sa-z0-9]", text.lower())
    out = []
    for word in words:
        squashed = _squash(word)
        out.append(ROMAN_VARIANTS.get(squashed, squashed))
    return " ".join(out)


def normalize(text: str) -> tuple[str, str]:
    script = detect_script(text)
    if script == "urdu":
        return script, normalize_urdu(text)
    return script, normalize_roman(text)
