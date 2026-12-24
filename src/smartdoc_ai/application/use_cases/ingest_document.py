from dataclasses import replace
from pathlib import Path

from smartdoc_ai.domain.entities.document import Document
from smartdoc_ai.domain.exceptions import DuplicateDocumentError
from smartdoc_ai.application.ports.document_repository import (
    DocumentRepository,
)
from smartdoc_ai.application.services.file_inspector import (
    inspect_document,
)
from smartdoc_ai.infrastructure.storage.local_storage import LocalStorage


class IngestDocument:
    def __init__(
        self,
        repository: DocumentRepository,
        storage: LocalStorage,
        max_size_bytes: int = 20 * 1024 * 1024,
    ) -> None:

        self.repository = repository
        self.storage = storage
        self.max_size_bytes = max_size_bytes

    def execute(self, path: Path) -> Document:

        document = inspect_document(
            path,
            max_size_bytes=self.max_size_bytes,
        )

        existing = self.repository.get_by_hash(
            document.sha256
        )

        if existing is not None:
            raise DuplicateDocumentError(
                f"Document already exists: {existing.filename}"
            )

        saved_path = self.storage.save(document)

        stored_document = replace(
            document,
            storage_path=saved_path,
        )

        try:
            self.repository.add(stored_document)
        except Exception:
            self.storage.delete(stored_document)
            raise

        return stored_document
