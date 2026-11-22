"""MiniRepo Serializers: safe data formatting."""

from __future__ import annotations
import json
from typing import Any


class JsonSerializer:
    def dumps(self, obj: Any) -> str:
        return json.dumps(obj)

    def loads(self, raw: str) -> Any:
        return json.loads(raw)
