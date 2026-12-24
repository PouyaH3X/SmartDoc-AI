
import shutil
from pathlib import Path

from smartdoc_ai.domain.entities.document import Document


CHUNK_SIZE = 1024 * 1024


class LocalStorage:

    def __init__(self, storage_dir: Path) -> None:
        self.storage_dir = storage_dir.expanduser().resolve()

        self.storage_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def _get_destination(self, document: Document) -> Path:
        if (
            not document.id
            or document.id in {".", ".."}
            or Path(document.id).name != document.id
        ):
            raise ValueError("Invalid document ID.")

        filename = f"{document.id}{document.extension}"

        return self.storage_dir / filename

    def save(self, document: Document) -> Path:

        source = document.source_path.expanduser().resolve()
        destination = self._get_destination(document)

        if not source.is_file():
            raise FileNotFoundError(
                f"Source file does not exist: {source}"
            )

        created = False

        try:
            with source.open("rb") as source_file:
                with destination.open("xb") as destination_file:

                    created = True

                    shutil.copyfileobj(
                        source_file,
                        destination_file,
                        length=CHUNK_SIZE
                    )

        except OSError:
            if created:
                destination.unlink(missing_ok=True)

            raise

        return destination

    def exists(self, document: Document) -> bool:
        destination = self._get_destination(document)

        return destination.is_file()

    def delete(self, document: Document) -> None:
        destination = self._get_destination(document)

        destination.unlink(missing_ok=True)
