class SmartDocError(Exception):
    """Base exception for SmartDoc AI."""
    pass


class InvalidDocumentError(SmartDocError):
    """Raised when a document is invalid."""
    pass


class UnsupportedDocumentError(SmartDocError):
    """Raised when a document format is unsupported."""
    pass


class DocumentTooLargeError(SmartDocError):
    """Raised when a document exceeds the maximum size."""
    pass


class DuplicateDocumentError(SmartDocError):
    """Raised when a document already exists."""
    pass
