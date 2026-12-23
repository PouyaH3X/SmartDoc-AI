from pathlib import Path
from collections.abc import Iterator
import hashlib
from uuid import uuid4

from smartdoc_ai.domain.entities.document import Document
from smartdoc_ai.domain.exceptions import InvalidDocumentError, DocumentTooLargeError, UnsupportedDocumentError
MAX_CHUNK_SIZE = 1024 * 1024


def iter_file_chunks(path: Path, chunk_size: int = MAX_CHUNK_SIZE) -> Iterator[bytes]:
    if not 0 < chunk_size <= MAX_CHUNK_SIZE:
        raise ValueError("Chunk size must be between 1 byte and 1 MB")
    with path.open("rb") as file:
        while True:
            chunk = file.read(chunk_size)
            if not chunk:
                break
            yield chunk


def calculate_file_hash(path: Path) -> str:
    hash_object = hashlib.sha256()
    for chunk in iter_file_chunks(path):
        hash_object.update(chunk)
    return hash_object.hexdigest()


def inspect_document(path: Path, max_size_bytes: int = 20 * 1024 * 1024) -> Document:

    if max_size_bytes <= 0:
        raise ValueError("Maximum file size must be positive.")

    path = path.expanduser()

    if not path.exists():
        raise InvalidDocumentError(
            f"Document does not exist: {path}"
        )

    if not path.is_file():
        raise InvalidDocumentError(
            f"Path is not a file: {path}"
        )

    allowed_extensions = {".pdf", ".txt"}

    if path.suffix.lower() not in allowed_extensions:
        raise UnsupportedDocumentError(
            f"Unsupported document format: {path.suffix}"
        )

    file_size = path.stat().st_size

    if file_size > max_size_bytes:
        raise DocumentTooLargeError(
            f"Document exceeds maximum size: {max_size_bytes} bytes."
        )

    file_hash = calculate_file_hash(path)

    document = Document(
        id=str(uuid4()),
        filename=path.name,
        source_path=path.resolve(),
        size_bytes=file_size,
        sha256=file_hash
    )

    return document
