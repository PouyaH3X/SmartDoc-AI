import sqlite3

from contextlib import contextmanager
from pathlib import Path
from collections.abc import Iterator


class Database:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path.expanduser().resolve()
        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(
            self.db_path,
            timeout=5.0
        )
        connection.row_factory = sqlite3.Row

        try:
            yield connection

            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()
