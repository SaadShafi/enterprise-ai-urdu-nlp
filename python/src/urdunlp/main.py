"""ASGI entry point: `uvicorn urdunlp.main:app`."""

from urdunlp.adapters.api.app import create_app

app = create_app()
