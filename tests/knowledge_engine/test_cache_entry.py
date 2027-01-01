from knowledge_engine.cache_entry import CacheEntry
from knowledge_engine.index_entry import IndexEntry


def test_cache_entry_is_alias_for_index_entry():
    assert CacheEntry is IndexEntry


def test_cache_entry_can_be_instantiated():
    entry = CacheEntry(
        entry_id="1",
        brand="Shure",
        model="SM58",
        category="Microfone",
        application="Vocal",
        tags=["dynamic", "vocal"],
        attributes={
            "polar_pattern": "cardioid",
            "phantom": False,
        },
    )

    assert entry.entry_id == "1"
    assert entry.brand == "Shure"
    assert entry.model == "SM58"
    assert entry.category == "Microfone"
    assert entry.application == "Vocal"
    assert entry.tags == ["dynamic", "vocal"]
    assert entry.attributes["polar_pattern"] == "cardioid"
    assert entry.attributes["phantom"] is False


def test_cache_entry_is_instance_of_index_entry():
    entry = CacheEntry(
        entry_id="1",
        brand="Shure",
        model="SM58",
        category="Microfone",
        application="Vocal",
        tags=[],
        attributes={},
    )

    assert isinstance(entry, IndexEntry)


