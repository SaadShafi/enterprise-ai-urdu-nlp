# Next steps: Urdu / Roman-Urdu NLP

The core of this project is implemented and tested (see [Features and API](features.md)).
These are the production upgrades planned next:

- [ ] Train on the full public dataset (Public Urdu sentiment corpora, Roman-Urdu datasets) and publish metrics in the model card
- [ ] Target architecture at scale: Offline training; model and dataset published on Hugging Face with a live Space demo.
- [ ] Observability: OpenTelemetry traces, Grafana dashboards, load-test results
- [ ] Hardening: rate limiting, signed model artifacts, SBOM and signed releases
- [ ] Demo video and a hosted live demo

## Target stack

- Hugging Face Transformers + Datasets
- PyTorch
- FastAPI
- Hugging Face Hub / Spaces
