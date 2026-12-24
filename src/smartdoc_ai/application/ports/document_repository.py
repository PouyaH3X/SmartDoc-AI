from typing import Protocol

from smartdoc_ai.domain.entities.document import Document


class DocumentRepository(Protocol):

    def add(self, document: Document) -> None:
        ...

    def get_by_hash(self, file_hash: str) -> Document | None:
        ...

    def get_by_id(self, document_id: str) -> Document | None:
        ...

    def list_all(self) -> list[Document]:
        ...
