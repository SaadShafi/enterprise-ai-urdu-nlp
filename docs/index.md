# Urdu / Roman-Urdu NLP

**Project 7 of 16 in [Enterprise AI Lab](https://github.com/SaadShafi/enterprise-ai-lab)** - Deep Learning - lead language: **Python**

Fine-tuned multilingual transformers for Urdu and Roman-Urdu sentiment and intent, published on Hugging Face.

## What you will build

**Java**

- Serving API and Spring AI client
- Sample customer-support integration

**Python**

- Dataset collection, cleaning and transliteration
- Fine-tuning XLM-R / mBERT and evaluation

## Architecture at a glance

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

Start with the [tutorial](tutorial/01-setup.md).
