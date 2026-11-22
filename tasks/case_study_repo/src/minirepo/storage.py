"""MiniRepo Storage Backend: handles structured key-value eviction and persistence."""

from __future__ import annotations
from typing import Any, Dict, Optional, Tuple
from minirepo.serializers import JsonSerializer


class StorageBackend:
    def __init__(self, capacity: int = 1000):
        self.capacity = capacity
        self._data: Dict[str, Tuple[str, Optional[float]]] = {}
        self._serializer = JsonSerializer()

    def store(self, key: str, value: Any, expires_at: Optional[float] = None) -> bool:
        if len(self._data) >= self.capacity and key not in self._data:
            # Simple LRU / first key eviction
            oldest = next(iter(self._data.keys()))
            del self._data[oldest]
        serialized = self._serializer.dumps(value)
        self._data[key] = (serialized, expires_at)
        return True

    def retrieve(self, key: str) -> Optional[Tuple[Any, Optional[float]]]:
        if key not in self._data:
            return None
        serialized, exp = self._data[key]
        val = self._serializer.loads(serialized)
        return val, exp

    def delete(self, key: str) -> bool:
        return self._data.pop(key, None) is not None

    def delete_matching(self, prefix: str) -> int:
        to_del = [k for k in self._data if k.startswith(prefix)]
        for k in to_del:
            del self._data[k]
        return len(to_del)
