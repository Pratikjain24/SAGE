"""MiniRepo Core Engine: coordinates transactions, in-memory caching, and validation."""

from __future__ import annotations
import time
from typing import Any, Dict, Optional
from minirepo.storage import StorageBackend
from minirepo.validators import validate_key, validate_ttl


class CacheEngine:
    def __init__(self, backend: Optional[StorageBackend] = None, default_ttl: int = 3600):
        self.backend = backend or StorageBackend()
        self.default_ttl = default_ttl

    def put(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        validate_key(key)
        eff_ttl = ttl if ttl is not None else self.default_ttl
        validate_ttl(eff_ttl)
        exp = time.time() + eff_ttl
        return self.backend.store(key, value, expires_at=exp)

    def get(self, key: str) -> Optional[Any]:
        validate_key(key)
        rec = self.backend.retrieve(key)
        if not rec:
            return None
        val, exp = rec
        if exp and time.time() > exp:
            self.backend.delete(key)
            return None
        return val

    def invalidate(self, key_prefix: str) -> int:
        return self.backend.delete_matching(key_prefix)
