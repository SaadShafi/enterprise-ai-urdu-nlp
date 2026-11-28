# Features and API

## What's implemented

- **Script detection**: Urdu (Nastaliq/Arabic script), Roman Urdu or English
- **Urdu normalisation**: Arabic-to-Urdu letter variants (ي to ی, ك to ک, ه to ہ), diacritic (aerab) removal, Urdu/Arabic-Indic digits to ASCII, and whitespace and tatweel cleanup
- **Roman-Urdu normalisation**: lower-casing, repeated-letter squashing, and a spelling-variant lexicon (`bht`/`bahut`/`bohot` to `bohat`, `nai`/`nhi` to `nahi`, ...)
- **Roman-to-Urdu transliteration**: a word lexicon plus greedy longest-match grapheme rules (`kh`, `sh`, `ch`, `gh`, aspirated consonants, long vowels)
- **Sentiment and intent classifiers** for banking customer support: character n-gram TF-IDF with logistic regression, trained on a bundled bilingual corpus (`data/corpus.py`). Character n-grams make the models robust to Roman-Urdu spelling variation. Cross-validated accuracy is reported
- **Java routing**: intent to support queue with priority, where negative complaints escalate, plus the same Urdu normalisation rules in Java for the JVM side

## API

| Method | Path | Service | Purpose |
| --- | --- | --- | --- |
| POST | `/v1/text/analyze` | Python | Script, normalised text, transliteration, sentiment and intent |
| GET | `/v1/text/model-report` | Python | Cross-validated accuracy of both classifiers |
| POST | `/api/v1/texts/route` | Java | Route an analysed message to a support queue |
