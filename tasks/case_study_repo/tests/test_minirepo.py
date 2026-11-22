"""Unit tests for MiniRepo."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import pytest
from minirepo.engine import CacheEngine
from minirepo.storage import StorageBackend


def test_engine_basic_put_get():
    engine = CacheEngine()
    engine.put("user:1", {"name": "Alice"})
    assert engine.get("user:1") == {"name": "Alice"}


def test_engine_invalidation():
    engine = CacheEngine()
    engine.put("user:1", "Alice")
    engine.put("user:2", "Bob")
    engine.put("item:1", "Hammer")
    assert engine.invalidate("user:") == 2
    assert engine.get("user:1") is None
    assert engine.get("item:1") == "Hammer"


def test_engine_invalid_keys():
    engine = CacheEngine()
    with pytest.raises(ValueError):
        engine.put("", "val")
    with pytest.raises(ValueError):
        engine.put("   ", "val")
