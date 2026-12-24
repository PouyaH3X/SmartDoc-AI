from pathlib import Path

import pytest

from smartdoc_ai.domain.entities.document import Document
from smartdoc_ai.domain.exceptions import DuplicateDocumentError
from smartdoc_ai.infrastructure.persistence.memory_repository import (
    InMemoryDocumentRepository,
)


def create_document(
    document_id: str,
    filename: str,
    file_hash: str,
) -> Document:

    return Document(
        id=document_id,
        filename=filename,
        source_path=Path(filename),
        size_bytes=1024,
        sha256=file_hash,
    )


def test_add_document():

    repository = InMemoryDocumentRepository()

    document = create_document(
        "uuid-001",
        "report.pdf",
        "ABC123",
    )

    repository.add(document)

    result = repository.get_by_hash("ABC123")

    assert result == document


def test_duplicate_document():

    repository = InMemoryDocumentRepository()

    document1 = create_document(
        "uuid-001",
        "report.pdf",
        "ABC123",
    )

    document2 = create_document(
        "uuid-002",
        "report-copy.pdf",
        "ABC123",
    )

    repository.add(document1)

    with pytest.raises(DuplicateDocumentError):
        repository.add(document2)


def test_list_all_documents():

    repository = InMemoryDocumentRepository()

    document1 = create_document(
        "uuid-001",
        "report.pdf",
        "ABC123",
    )

    document2 = create_document(
        "uuid-002",
        "notes.txt",
        "XYZ456",
    )

    repository.add(document1)
    repository.add(document2)

    documents = repository.list_all()

    assert len(documents) == 2
