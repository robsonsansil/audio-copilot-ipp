import pytest

from knowledge_engine.cache_engine import CacheEngine
from knowledge_engine.index_entry import IndexEntry


def create_entry(
    entry_id: str = "1",
    brand: str = "Shure",
    model: str = "SM58",
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand=brand,
        model=model,
        category="Microfone",
        application="Vocal",
        tags=["dynamic", "vocal"],
        attributes={
            "polar_pattern": "cardioid",
        },
    )


def test_new_cache_is_empty():
    cache = CacheEngine()

    assert cache.size() == 0
    assert cache.is_loaded() is False
    assert cache.entries() == []


def test_load_entries():
    cache = CacheEngine()

    e1 = create_entry("1")
    e2 = create_entry("2", model="Beta58A")

    cache.load([e1, e2])

    assert cache.size() == 2
    assert cache.is_loaded() is True


def test_entries_preserve_order():
    cache = CacheEngine()

    e1 = create_entry("1")
    e2 = create_entry("2")
    e3 = create_entry("3")

    cache.load([e1, e2, e3])

    assert cache.entries() == [e1, e2, e3]


def test_get_existing_entry():
    cache = CacheEngine()

    entry = create_entry()

    cache.load([entry])

    assert cache.get("1") is entry


def test_get_unknown_entry():
    cache = CacheEngine()

    assert cache.get("999") is None


def test_contains_existing_entry():
    cache = CacheEngine()

    entry = create_entry()

    cache.load([entry])

    assert cache.contains("1") is True


def test_contains_unknown_entry():
    cache = CacheEngine()

    assert cache.contains("999") is False


def test_clear():
    cache = CacheEngine()

    cache.load([create_entry()])

    cache.clear()

    assert cache.size() == 0
    assert cache.is_loaded() is False
    assert cache.entries() == []


def test_reload():
    cache = CacheEngine()

    cache.load([create_entry("1")])

    cache.reload([create_entry("2")])

    assert cache.size() == 1
    assert cache.contains("1") is False
    assert cache.contains("2") is True


def test_duplicate_entry_id():
    cache = CacheEngine()

    e1 = create_entry("1")
    e2 = create_entry("1", model="Beta58A")

    with pytest.raises(ValueError):
        cache.load([e1, e2])


def test_entries_returns_empty_list():
    cache = CacheEngine()

    assert cache.entries() == []


def test_repr():
    cache = CacheEngine()

    text = repr(cache)

    assert "CacheEngine" in text


