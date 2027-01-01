import pytest

from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.knowledge_api import KnowledgeAPI
from knowledge_engine.search_query import SearchQuery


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
def knowledge() -> KnowledgeAPI:
    api = KnowledgeAPI()

    api.load(
        [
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
    )

    return api


def test_same_object_reference(knowledge):
    entry_a = knowledge.get("1")
    entry_b = knowledge.get("1")

    assert entry_a is entry_b


def test_find_returns_same_reference(knowledge):
    entry = knowledge.get("1")

    result = knowledge.find("SM58")

    assert len(result) == 1
    assert result[0] is entry


def test_search_returns_same_reference(knowledge):
    entry = knowledge.get("1")

    result = knowledge.search(
        SearchQuery(
            model="SM58",
        )
    )

    assert result.count == 1
    assert result.entries[0] is entry


def test_entries_are_unique(knowledge):
    ids = [entry.entry_id for entry in knowledge.find("Shure")]

    assert len(ids) == len(set(ids))


def test_search_does_not_duplicate_results(knowledge):
    result = knowledge.search(
        SearchQuery(
            brand="Shure",
        )
    )

    ids = [entry.entry_id for entry in result.entries]

    assert len(ids) == len(set(ids))


def test_search_preserves_library_order(knowledge):
    result = knowledge.search(
        SearchQuery(
            brand="Shure",
        )
    )

    assert [entry.entry_id for entry in result.entries] == [
        "1",
        "2",
    ]


def test_find_preserves_library_order(knowledge):
    result = knowledge.find("Microfone")

    assert [entry.entry_id for entry in result] == [
        "1",
        "2",
    ]


def test_cache_contains_only_one_instance(knowledge):
    first = knowledge.get("1")
    second = knowledge.get("1")
    third = knowledge.find("SM58")[0]

    assert first is second
    assert second is third


def test_reload_keeps_consistency(knowledge):
    original = knowledge.get("1")

    knowledge.reload(
        [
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
    )

    reloaded = knowledge.get("1")

    assert reloaded.entry_id == original.entry_id
    assert reloaded.model == original.model


def test_statistics_are_consistent(knowledge):
    stats = knowledge.statistics()

    assert stats["entry_count"] == knowledge.size()
    assert stats["loaded"] is True
    assert stats["brand_count"] == len(knowledge.list_brands())
    assert stats["model_count"] == len(knowledge.list_models())
    assert stats["category_count"] == len(knowledge.list_categories())
    assert stats["application_count"] == len(
        knowledge.list_applications()
    )
    assert stats["tag_count"] == len(knowledge.list_tags())


