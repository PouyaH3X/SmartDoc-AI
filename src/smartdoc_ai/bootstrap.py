
from pathlib import Path

from smartdoc_ai.application.use_cases.ingest_document import (
    IngestDocument,
)

from smartdoc_ai.application.ports.document_repository import (
    DocumentRepository,
)

from smartdoc_ai.infrastructure.persistence.sqlite_repository import (
    SQLiteDocumentRepository,
)

from smartdoc_ai.infrastructure.storage.local_storage import (
    LocalStorage,
)


def build_document_repository() -> DocumentRepository:

    return SQLiteDocumentRepository(
        db_path=Path("data/smartdoc.db")
    )


def build_ingestion_use_case() -> IngestDocument:

    repository = build_document_repository()

    storage = LocalStorage(
        storage_dir=Path("data/uploads")
    )

    return IngestDocument(
        repository=repository,
        storage=storage,
    )
