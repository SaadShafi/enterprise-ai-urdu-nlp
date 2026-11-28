# ruff: noqa: RUF001 - Urdu letters are intentional
"""Rule-based Roman Urdu -> Urdu script transliteration (lexicon + grapheme rules)."""

from __future__ import annotations

import re

LEXICON: dict[str, str] = {
    "mera": "میرا",
    "meri": "میری",
    "mere": "میرے",
    "hai": "ہے",
    "hain": "ہیں",
    "nahi": "نہیں",
    "kya": "کیا",
    "acha": "اچھا",
    "achi": "اچھی",
    "bohat": "بہت",
    "account": "اکاؤنٹ",
    "card": "کارڈ",
    "paise": "پیسے",
    "shukriya": "شکریہ",
    "theek": "ٹھیک",
    "kar": "کر",
    "do": "دو",
    "ka": "کا",
    "ki": "کی",
    "ke": "کے",
    "se": "سے",
    "ko": "کو",
    "main": "میں",
    "aap": "آپ",
    "hum": "ہم",
    "bank": "بینک",
    "please": "پلیز",
    "salam": "سلام",
    "khata": "کھاتہ",
    "band": "بند",
    "bura": "برا",
}

# longest graphemes first
RULES: tuple[tuple[str, str], ...] = (
    ("kh", "خ"),
    ("gh", "غ"),
    ("sh", "ش"),
    ("ch", "چ"),
    ("zh", "ژ"),
    ("bh", "بھ"),
    ("ph", "پھ"),
    ("th", "تھ"),
    ("dh", "دھ"),
    ("jh", "جھ"),
    ("kh", "کھ"),
    ("aa", "ا"),
    ("ee", "ی"),
    ("oo", "و"),
    ("ai", "ے"),
    ("au", "و"),
    ("a", "ا"),
    ("b", "ب"),
    ("p", "پ"),
    ("t", "ت"),
    ("j", "ج"),
    ("d", "د"),
    ("r", "ر"),
    ("z", "ز"),
    ("s", "س"),
    ("f", "ف"),
    ("q", "ق"),
    ("k", "ک"),
    ("g", "گ"),
    ("l", "ل"),
    ("m", "م"),
    ("n", "ن"),
    ("w", "و"),
    ("v", "و"),
    ("h", "ہ"),
    ("y", "ی"),
    ("i", "ی"),
    ("e", "ے"),
    ("o", "و"),
    ("u", "و"),
    ("c", "ک"),
    ("x", "کس"),
)


def transliterate_word(word: str) -> str:
    if word in LEXICON:
        return LEXICON[word]
    out, i = [], 0
    while i < len(word):
        for latin, urdu in RULES:
            if word.startswith(latin, i):
                # short vowels inside a word are usually not written in Urdu
                if latin in {"a", "i", "u"} and 0 < i < len(word) - 1:
                    urdu = ""
                out.append(urdu)
                i += len(latin)
                break
        else:
            out.append(word[i])
            i += 1
    return "".join(out)


def transliterate(text: str) -> str:
    return " ".join(transliterate_word(w) for w in re.findall(r"[a-z]+|\S", text.lower()))
