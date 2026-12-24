
from pathlib import Path

import pytest

from smartdoc_ai.domain.entities.document import Document
from smartdoc_ai.domain.exceptions import DuplicateDocumentError

from smartdoc_ai.infrastructure.persistence.sqlite_repository import (
    SQLiteDocumentRepository,
)


@pytest.fixture
def repository(tmp_path):

    db_path = tmp_path / "test.db"

    return SQLiteDocumentRepository(db_path)


def create_document(
    document_id: str,
    filename: str,
    file_hash: str,
) -> Document:

    source = Path(filename)

    return Document(
        id=document_id,
        filename=filename,
        source_path=source,
        size_bytes=1024,
        sha256=file_hash,
    )


def test_add_document(repository):

    document = create_document(
        "uuid-001",
        "report.pdf",
        "ABC123",
    )

    repository.add(document)

    result = repository.get_by_hash("ABC123")

    assert result is not None
    assert result.id == "uuid-001"
    assert result.filename == "report.pdf"


def test_duplicate_hash(repository):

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


def test_get_by_id(repository):

    document = create_document(
        "uuid-001",
        "report.pdf",
        "ABC123",
    )

    repository.add(document)

    result = repository.get_by_id("uuid-001")

    assert result == document


def test_list_all(repository):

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


def test_persistence_after_reopening(tmp_path):

    db_path = tmp_path / "smartdoc.db"

    document = create_document(
        "uuid-001",
        "report.pdf",
        "ABC123",
    )

    first_repository = SQLiteDocumentRepository(db_path)

    first_repository.add(document)

    second_repository = SQLiteDocumentRepository(db_path)

    result = second_repository.get_by_id("uuid-001")

    assert result == document
