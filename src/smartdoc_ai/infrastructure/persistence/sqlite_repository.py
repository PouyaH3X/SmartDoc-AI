import sqlite3

from datetime import datetime
from pathlib import Path

from smartdoc_ai.domain.entities.document import Document
from smartdoc_ai.domain.exceptions import DuplicateDocumentError

from smartdoc_ai.infrastructure.persistence.database import Database


class SQLiteDocumentRepository:

    def __init__(self, db_path: Path) -> None:
        self.database = Database(db_path)
        self.initialize()

    def initialize(self) -> None:

        query = """
        CREATE TABLE IF NOT EXISTS documents (

            id TEXT PRIMARY KEY,

            filename TEXT NOT NULL,

            source_path TEXT NOT NULL,

            size_bytes INTEGER NOT NULL CHECK(size_bytes >= 0),

            sha256 TEXT NOT NULL UNIQUE,

            storage_path TEXT,

            created_at TEXT NOT NULL
        );
        """

        with self.database.connect() as connection:
            connection.execute(query)

    def add(self, document: Document) -> None:

        query = """
        INSERT INTO documents (
            id,
            filename,
            source_path,
            size_bytes,
            sha256,
            storage_path,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?);
        """

        try:
            with self.database.connect() as connection:

                connection.execute(
                    query,
                    (
                        document.id,
                        document.filename,
                        str(document.source_path),
                        document.size_bytes,
                        document.sha256,
                        (
                            str(document.storage_path)
                            if document.storage_path is not None
                            else None
                        ),
                        document.created_at.isoformat(),
                    )
                )

        except sqlite3.IntegrityError as exc:
            raise DuplicateDocumentError(
                "Document ID or SHA256 already exists."
            ) from exc

    @staticmethod
    def _row_to_document(row: sqlite3.Row) -> Document:

        storage_path = (
            Path(row["storage_path"])
            if row["storage_path"] is not None
            else None
        )

        return Document(
            id=row["id"],
            filename=row["filename"],
            source_path=Path(row["source_path"]),
            size_bytes=row["size_bytes"],
            sha256=row["sha256"],
            storage_path=storage_path,
            created_at=datetime.fromisoformat(row["created_at"]),
        )

    def get_by_hash(self, file_hash: str) -> Document | None:

        query = """
        SELECT *
        FROM documents
        WHERE sha256 = ?;
        """

        with self.database.connect() as connection:

            row = connection.execute(
                query,
                (file_hash,)
            ).fetchone()

        if row is None:
            return None

        return self._row_to_document(row)

    def get_by_id(self, document_id: str) -> Document | None:

        query = """
        SELECT *
        FROM documents
        WHERE id = ?;
        """

        with self.database.connect() as connection:

            row = connection.execute(
                query,
                (document_id,)
            ).fetchone()

        if row is None:
            return None

        return self._row_to_document(row)

    def list_all(self) -> list[Document]:

        query = """
        SELECT *
        FROM documents
        ORDER BY created_at ASC, id ASC;
        """

        with self.database.connect() as connection:

            rows = connection.execute(query).fetchall()

        return [
            self._row_to_document(row)
            for row in rows
        ]
