
from pathlib import Path

from smartdoc_ai.application.use_cases.ingest_document import (
    IngestDocument,
)

from smartdoc_ai.infrastructure.persistence.memory_repository import (
    InMemoryDocumentRepository,
)

from smartdoc_ai.infrastructure.storage.local_storage import (
    LocalStorage,
)


def build_ingestion_use_case() -> IngestDocument:

    # Create repository
    repository = InMemoryDocumentRepository()

    # Create storage
    storage = LocalStorage(
        storage_dir=Path("data/uploads")
    )

    ingestion = IngestDocument(
        repository=repository,
        storage=storage,
    )

    return ingestion
