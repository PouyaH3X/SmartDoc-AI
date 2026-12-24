from pathlib import Path

from smartdoc_ai.application.use_cases.ingest_document import (
    IngestDocument,
)
from smartdoc_ai.infrastructure.persistence.memory_repository import (
    InMemoryDocumentRepository,
)
from smartdoc_ai.infrastructure.storage.local_storage import LocalStorage


repository = InMemoryDocumentRepository()

storage = LocalStorage(
    Path("data/uploads")
)

ingestion = IngestDocument(
    repository=repository,
    storage=storage,
)

document = ingestion.execute(
    Path("sample_documents/test.txt")
)

print("Document registered successfully!")
print("ID:", document.id)
print("Filename:", document.filename)
print("SHA256:", document.sha256)
print("Stored at:", document.storage_path)

print("Total documents:", len(repository.list_all()))


ingestion.execute(
    Path("sample_documents/test.txt")
)
