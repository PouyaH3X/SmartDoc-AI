from smartdoc_ai.domain.entities.document import Document
from smartdoc_ai.domain.exceptions import (
    DuplicateDocumentError,
)


class InMemoryDocumentRepository:
    def __init__(self) -> None:
        self._document: dict[str, Document] = {}
        self._hash_index: dict[str, str] = {}

    def add(self, document: Document) -> None:

        if document.sha256 in self._hash_index:
            raise DuplicateDocumentError(f"Document already exists : {document.filename}")

        if document.id in self._document:
            raise DuplicateDocumentError(f"Document ID already exists : {document.id}")

        self._document[document.id] = document
        self._hash_index[document.sha256] = document.id

    def get_by_hash(self, file_hash: str) -> Document | None:
        document_id = self._hash_index.get(file_hash)

        if document_id is None:
            return None

        return self._document.get(document_id)

    def get_by_id(self, document_id: str) -> Document | None:
        return self._document.get(document_id)

    def list_all(self) -> list[Document]:
        return list(self._document.values())
