# from app.core.config import get_settings

# settings = get_settings()

# print(f"App Name: {settings.app_name}")
# print(f"GEMINI API Key: {settings.gemini_api_key}")

from app.services.ingestion import load_file, chunk_documents
from pathlib import Path

docs = load_file(Path("data/sample_kb/HR Operations Runbook.md"))
chunked_docs = chunk_documents(docs)

print(len(chunked_docs))