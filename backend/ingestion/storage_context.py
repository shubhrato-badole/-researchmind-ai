"""Request-scoped metadata for storage values shared with existing loader signatures.

File upload endpoints set this context before calling a loader. The loader calls
process_and_store synchronously, which reads the S3 key and writes it in the same
PostgreSQL INSERT as the document row. Website/YouTube ingestion defaults to None.
"""

from contextvars import ContextVar, Token

_current_s3_key: ContextVar[str | None] = ContextVar("researchmind_current_s3_key", default=None)


def set_current_s3_key(s3_key: str | None) -> Token:
    return _current_s3_key.set(s3_key)


def reset_current_s3_key(token: Token) -> None:
    _current_s3_key.reset(token)


def get_current_s3_key() -> str | None:
    return _current_s3_key.get()
