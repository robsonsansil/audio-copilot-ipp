import pytest

from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.knowledge_api import KnowledgeAPI


def create_entry(
    entry_id: str,
    brand: str = "Shure",
    model: str = "SM58",
    category: str = "Microfone",
    application: str = "Vocal",
    tags: list[str] | None = None,
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand=brand,
        model=model,
        category=category,
        application=application,
        tags=tags or ["dynamic", "vocal"],
        attributes={},
    )


def create_entries() -> list[IndexEntry]:
    return [
        create_entry("1"),
        create_entry("2", model="Beta58A"),
        create_entry(
            "3",
            brand="Yamaha",
            model="DXR12",
            category="Speaker",
            application="PA",
            tags=["active"],
        ),
    ]


def test_new_api_is_not_loaded():
    api = KnowledgeAPI()

    assert api.is_loaded() is False
    assert api.size() == 0


def test_load_library():
    api = KnowledgeAPI()

    api.load(create_entries())

    assert api.is_loaded() is True
    assert api.size() == 3


def test_reload_library():
    api = KnowledgeAPI()

    api.load([create_entry("1")])

    api.reload(create_entries())

    assert api.is_loaded() is True
    assert api.size() == 3

    assert api.get("1") is not None
    assert api.get("2") is not None
    assert api.get("3") is not None


def test_clear_library():
    api = KnowledgeAPI()

    api.load(create_entries())

    api.manager.clear()

    assert api.is_loaded() is False
    assert api.size() == 0


def test_load_twice_replaces_previous_library():
    api = KnowledgeAPI()

    api.load([create_entry("1")])

    api.load(
        [
            create_entry(
                "10",
                brand="Yamaha",
                model="DXR10",
                category="Speaker",
                application="PA",
                tags=["active"],
            )
        ]
    )

    assert api.size() == 1
    assert api.get("1") is None
    assert api.get("10") is not None


def test_reload_preserves_api_state():
    api = KnowledgeAPI()

    api.load(create_entries())

    first_statistics = api.statistics()

    api.reload(create_entries())

    second_statistics = api.statistics()

    assert second_statistics["loaded"] is True
    assert second_statistics["entry_count"] == 3
    assert second_statistics["brand_count"] == 2
    assert second_statistics["model_count"] == 3

    assert first_statistics["entry_count"] == second_statistics["entry_count"]


def test_loading_does_not_duplicate_entries():
    api = KnowledgeAPI()

    entries = create_entries()

    api.load(entries)

    size_before = api.size()

    api.reload(entries)

    size_after = api.size()

    assert size_before == size_after == 3


def test_loading_preserves_objects():
    api = KnowledgeAPI()

    entries = create_entries()

    api.load(entries)

    original = api.get("1")

    api.reload(entries)

    loaded = api.get("1")

    assert loaded is entries[0]
    assert loaded.entry_id == original.entry_id


