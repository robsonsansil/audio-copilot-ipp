import pytest

from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.knowledge_manager import KnowledgeManager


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


@pytest.fixture
def manager() -> KnowledgeManager:
    return KnowledgeManager()


def test_new_manager_is_empty(manager):
    assert manager.is_loaded() is False
    assert manager.size() == 0


def test_load(manager):
    entries = [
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

    manager.load(entries)

    assert manager.is_loaded() is True
    assert manager.size() == 3

    assert manager.cache.get("1") is entries[0]
    assert manager.cache.get("2") is entries[1]
    assert manager.cache.get("3") is entries[2]


def test_reload(manager):
    manager.load([create_entry("1")])

    manager.reload(
        [
            create_entry("2"),
            create_entry("3"),
        ]
    )

    assert manager.size() == 2

    assert manager.cache.get("1") is None
    assert manager.cache.get("2") is not None
    assert manager.cache.get("3") is not None


def test_clear(manager):
    manager.load([create_entry("1")])

    manager.clear()

    assert manager.is_loaded() is False
    assert manager.size() == 0

    assert manager.cache.entries() == []
    assert manager.index.brand_index.count_entries() == 0
    assert manager.index.model_index.count_entries() == 0
    assert manager.index.category_index.count_entries() == 0
    assert manager.index.application_index.count_entries() == 0
    assert manager.index.tag_index.count_entries() == 0
    assert manager.index.attribute_index.count_entries() == 0


def test_validate(manager):
    assert manager.validate() is True


def test_cache_property(manager):
    assert manager.cache is not None


def test_index_property(manager):
    assert manager.index is not None


def test_search_property(manager):
    assert manager.search is not None


def test_repr(manager):
    text = repr(manager)

    assert "KnowledgeManager" in text
    assert "loaded=False" in text
    assert "entries=0" in text


