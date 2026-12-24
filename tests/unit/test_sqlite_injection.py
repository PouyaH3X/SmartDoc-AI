import pytest

from smartdoc_ai.application.use_cases.ingest_document import (
    IngestDocument,
)

from smartdoc_ai.domain.exceptions import DuplicateDocumentError

from smartdoc_ai.infrastructure.persistence.sqlite_repository import (
    SQLiteDocumentRepository,
)

from smartdoc_ai.infrastructure.storage.local_storage import (
    LocalStorage,
)


def test_ingestion_persists_across_repository_instances(tmp_path):

    source = tmp_path / "report.txt"

    source.write_text(
        "Hello SmartDoc AI",
        encoding="utf-8"
    )

    db_path = tmp_path / "smartdoc.db"
    uploads_path = tmp_path / "uploads"

    repository1 = SQLiteDocumentRepository(db_path)
    storage1 = LocalStorage(uploads_path)

    ingestion1 = IngestDocument(
        repository=repository1,
        storage=storage1,
    )

    document = ingestion1.execute(source)

    assert document.storage_path is not None
    assert document.storage_path.is_file()

    repository2 = SQLiteDocumentRepository(db_path)
    storage2 = LocalStorage(uploads_path)

    ingestion2 = IngestDocument(
        repository=repository2,
        storage=storage2,
    )

    with pytest.raises(DuplicateDocumentError):
        ingestion2.execute(source)

    assert len(repository2.list_all()) == 1
