
import pytest

from smartdoc_ai.application.use_cases.ingest_document import (
    IngestDocument,
)

from smartdoc_ai.domain.exceptions import DuplicateDocumentError

from smartdoc_ai.infrastructure.persistence.memory_repository import (
    InMemoryDocumentRepository,
)

from smartdoc_ai.infrastructure.storage.local_storage import (
    LocalStorage,
)


@pytest.fixture
def ingestion_service(tmp_path):

    repository = InMemoryDocumentRepository()

    storage = LocalStorage(
        tmp_path / "uploads"
    )

    return IngestDocument(
        repository=repository,
        storage=storage,
    ), repository


def test_document_ingestion(ingestion_service, tmp_path):

    ingestion, repository = ingestion_service

    source = tmp_path / "test.txt"
    source.write_text("Hello SmartDoc AI", encoding="utf-8")

    document = ingestion.execute(source)

    assert document.storage_path is not None
    assert document.storage_path.is_file()

    assert document.storage_path.read_bytes() == source.read_bytes()

    assert repository.get_by_hash(document.sha256) == document


def test_duplicate_document_is_rejected(ingestion_service, tmp_path):

    ingestion, repository = ingestion_service

    source = tmp_path / "test.txt"
    source.write_text("Hello SmartDoc AI", encoding="utf-8")

    first_document = ingestion.execute(source)

    with pytest.raises(DuplicateDocumentError):
        ingestion.execute(source)

    assert len(repository.list_all()) == 1
