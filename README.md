# Urdu / Roman-Urdu NLP

[![Java CI](https://github.com/SaadShafi/enterprise-ai-urdu-nlp/actions/workflows/java-ci.yml/badge.svg)](https://github.com/SaadShafi/enterprise-ai-urdu-nlp/actions/workflows/java-ci.yml) [![Python CI](https://github.com/SaadShafi/enterprise-ai-urdu-nlp/actions/workflows/python-ci.yml/badge.svg)](https://github.com/SaadShafi/enterprise-ai-urdu-nlp/actions/workflows/python-ci.yml) [![CodeQL](https://github.com/SaadShafi/enterprise-ai-urdu-nlp/actions/workflows/codeql.yml/badge.svg)](https://github.com/SaadShafi/enterprise-ai-urdu-nlp/actions/workflows/codeql.yml) ![License](https://img.shields.io/badge/license-Apache--2.0-blue) ![Java](https://img.shields.io/badge/Java-21-orange) ![Python](https://img.shields.io/badge/Python-3.12-blue)

> **Project 7 of 16** in [**Enterprise AI Lab**](https://github.com/SaadShafi/enterprise-ai-lab): open-source, production-grade AI in Java + Python.
> Category: **Deep Learning** - Lead language: **Python**

Fine-tuned multilingual transformers for Urdu and Roman-Urdu sentiment and intent, published on Hugging Face.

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


## Architecture

```mermaid
flowchart LR
    client["Client / upstream system"] -->|HTTPS + OAuth2 JWT| api
    subgraph java["Java 21 - Spring Boot (hexagonal)"]
        api["REST adapter<br/>/api/v1/analyses"] --> uc["Use case<br/>TextService"]
        uc --> policy["RiskPolicy<br/>(domain)"]
        uc --> audit["Audit adapter<br/>(masked)"]
        uc --> mlc["ML client adapter<br/>circuit breaker"]
    end
    subgraph py["Python 3.12 - FastAPI (clean architecture)"]
        ep["/v1/predict<br/>service token"] --> svc["PredictionService"] --> strat["ModelStrategy<br/>baseline, then trained model"]
    end
    mlc -->|REST, X-Service-Token| ep
```

| | Java (enterprise) | Python (AI) |
| --- | --- | --- |
| Role | Serving API and Spring AI client<br/>Sample customer-support integration | Dataset collection, cleaning and transliteration<br/>Fine-tuning XLM-R / mBERT and evaluation |
| Framework | Spring Boot 3, Java 21 | FastAPI, Python 3.12 |
| Architecture | Hexagonal (ports and adapters), enforced by ArchUnit | Clean architecture |

**Target stack:** Hugging Face Transformers + Datasets, PyTorch, FastAPI, Hugging Face Hub / Spaces

**Design patterns:** Pipeline, Strategy (tokeniser / normaliser), Repository (datasets)

**System design:** Offline training; model and dataset published on Hugging Face with a live Space demo.

**Big data:** Optional: Spark only for a large scraped web corpus.

## Quick start

```bash
git clone https://github.com/SaadShafi/enterprise-ai-urdu-nlp.git && cd enterprise-ai-urdu-nlp

# Python model service
cd python && uv sync && uv run pytest
ML_ENVIRONMENT=dev uv run uvicorn urdunlp.main:app --reload   # http://localhost:8000/docs

# Java enterprise service (new terminal)
cd java && ./gradlew test bootRun                                  # http://localhost:8080

# Or the whole stack
cp .env.example .env && docker compose up --build
```

## Security

Security is a prerequisite here, not an afterthought:

- OAuth2/OIDC JWT with the `ai.analyze` scope, deny-by-default authorisation
- Validation at every boundary, request size limits, no internal errors leaked
- Service-to-service token (constant-time check); the service refuses to start without secrets outside dev
- Fail-safe circuit breaker: a model outage routes cases to manual review, never auto-approves
- Masked identifiers in the audit trail; non-root, minimal container images
- CodeQL, Dependabot, dependency review and pip-audit on every change

Project focus: Data licensing; Removal of personal data from scraped text; Toxicity filtering.
See the [threat model](docs/security/threat-model.md) and [SECURITY.md](SECURITY.md).

## Tutorial

A step-by-step tutorial lives in [`docs/`](docs/index.md) (MkDocs Material):
[setup](docs/tutorial/01-setup.md) - [architecture](docs/tutorial/02-architecture.md) -
[Python service](docs/tutorial/03-python-model-service.md) - [Java service](docs/tutorial/04-java-service.md) -
[security](docs/tutorial/05-security.md) - [deploy and extend](docs/tutorial/06-deploy-and-extend.md)

```bash
pip install mkdocs-material && mkdocs serve   # http://localhost:8000
```

## Repository layout

```text
java/      Spring Boot service (domain, application, adapter, config)
python/    FastAPI model service (domain, application, adapters)
docs/      Tutorial, system design, ADRs, threat model, model card, roadmap
.github/   CI (Java, Python, CodeQL, docs, dependency review), Dependabot, templates
```

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[Apache License 2.0](LICENSE). Built by [Muhammad Saad Shafi](https://saadshafi.com) as part of [Enterprise AI Lab](https://github.com/SaadShafi/enterprise-ai-lab).
