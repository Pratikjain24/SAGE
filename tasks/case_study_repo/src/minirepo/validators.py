"""MiniRepo Validators: key and parameter sanitization."""

from __future__ import annotations


def validate_key(key: str) -> None:
    if not isinstance(key, str) or not key.strip():
        raise ValueError("Invalid cache key: must be non-empty string")
    if len(key) > 256:
        raise ValueError("Key exceeds maximum length of 256 characters")


def validate_ttl(ttl: int) -> None:
    if not isinstance(ttl, (int, float)) or ttl < 0:
        raise ValueError("TTL must be non-negative number")
