from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Document:
    id: str
    filename: str
    source_path: Path
    size_bytes: int
    sha256: str
    storage_path: Path | None = None
    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    @property
    def extension(self) -> str:
        return self.source_path.suffix.lower()
