import pytest

from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.knowledge_api import KnowledgeAPI
from knowledge_engine.search_query import SearchQuery
from knowledge_engine.search_result import SearchResult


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
def api() -> KnowledgeAPI:
    knowledge = KnowledgeAPI()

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

    knowledge.load(entries)

    return knowledge


def test_new_api_is_empty():
    knowledge = KnowledgeAPI()

    assert knowledge.is_loaded() is False
    assert knowledge.size() == 0


def test_load():
    knowledge = KnowledgeAPI()

    knowledge.load([create_entry("1")])

    assert knowledge.is_loaded() is True
    assert knowledge.size() == 1


def test_reload():
    knowledge = KnowledgeAPI()

    knowledge.load([create_entry("1")])

    knowledge.reload(
        [
            create_entry("2"),
            create_entry("3"),
        ]
    )

    assert knowledge.size() == 2

    assert knowledge.get("1") is None
    assert knowledge.get("2") is not None
    assert knowledge.get("3") is not None


def test_validate(api):
    assert api.validate() is True


def test_find(api):
    result = api.find("Shure")

    assert len(result) == 2


def test_search(api):
    result = api.search(
        SearchQuery(
            brand="Shure",
        )
    )

    assert isinstance(result, SearchResult)
    assert result.count == 2


def test_get(api):
    entry = api.get("1")

    assert entry is not None
    assert entry.model == "SM58"


def test_get_unknown(api):
    assert api.get("999") is None


def test_list_brands(api):
    assert api.list_brands() == [
        "shure",
        "yamaha",
    ]


def test_list_models(api):
    assert api.list_models() == [
        "beta58a",
        "dxr12",
        "sm58",
    ]


def test_list_categories(api):
    assert api.list_categories() == [
        "microfone",
        "speaker",
    ]


def test_list_applications(api):
    assert api.list_applications() == [
        "pa",
        "vocal",
    ]


def test_list_tags(api):
    assert api.list_tags() == [
        "active",
        "dynamic",
        "vocal",
    ]


def test_is_loaded(api):
    assert api.is_loaded() is True


def test_size(api):
    assert api.size() == 3


def test_statistics(api):
    stats = api.statistics()

    assert stats["entry_count"] == 3
    assert stats["loaded"] is True
    assert stats["brand_count"] == 2
    assert stats["model_count"] == 3
    assert stats["category_count"] == 2
    assert stats["application_count"] == 2
    assert stats["tag_count"] == 3
    assert stats["attribute_count"] == 0

    assert "search_count" in stats
    assert "last_result_count" in stats


def test_manager_property(api):
    assert api.manager is not None


def test_repr(api):
    text = repr(api)

    assert "KnowledgeAPI" in text
    assert "loaded=True" in text
    assert "entries=3" in text


