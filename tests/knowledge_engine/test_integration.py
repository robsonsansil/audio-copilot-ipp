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


def test_complete_load_flow(knowledge):
    assert knowledge.is_loaded() is True
    assert knowledge.size() == 3


def test_complete_search_flow(knowledge):
    result = knowledge.search(
        SearchQuery(
            brand="Shure",
        )
    )

    assert isinstance(result, SearchResult)
    assert result.count == 2


def test_complete_find_flow(knowledge):
    result = knowledge.find("DXR12")

    assert len(result) == 1
    assert result[0].model == "DXR12"


def test_complete_get_flow(knowledge):
    entry = knowledge.get("2")

    assert entry is not None
    assert entry.model == "Beta58A"


def test_complete_listing_flow(knowledge):
    assert knowledge.list_brands() == [
        "shure",
        "yamaha",
    ]

    assert knowledge.list_categories() == [
        "microfone",
        "speaker",
    ]

    assert knowledge.list_models() == [
        "beta58a",
        "dxr12",
        "sm58",
    ]


def test_complete_statistics_flow(knowledge):
    stats = knowledge.statistics()

    assert stats["loaded"] is True
    assert stats["entry_count"] == 3
    assert stats["brand_count"] == 2
    assert stats["model_count"] == 3
    assert stats["category_count"] == 2
    assert stats["application_count"] == 2
    assert stats["tag_count"] == 3


def test_reload_updates_everything():
    api = KnowledgeAPI()

    api.load([create_entry("1")])

    api.reload(
        [
            create_entry(
                "10",
                brand="Yamaha",
                model="MG16XU",
                category="Console",
                application="Mixagem",
                tags=["analog"],
            ),
            create_entry(
                "20",
                brand="RCF",
                model="ART912",
                category="Speaker",
                application="PA",
                tags=["active"],
            ),
        ]
    )

    assert api.size() == 2
    assert api.get("1") is None
    assert api.get("10") is not None
    assert api.get("20") is not None

    assert api.list_brands() == [
        "rcf",
        "yamaha",
    ]


def test_search_after_reload():
    api = KnowledgeAPI()

    api.load([create_entry("1")])

    api.reload(
        [
            create_entry(
                "10",
                brand="Yamaha",
                model="MG16XU",
                category="Console",
                application="Mixagem",
                tags=["analog"],
            )
        ]
    )

    result = api.search(
        SearchQuery(
            brand="Yamaha",
        )
    )

    assert result.count == 1
    assert result.entries[0].model == "MG16XU"


def test_find_after_reload():
    api = KnowledgeAPI()

    api.load([create_entry("1")])

    api.reload(
        [
            create_entry(
                "10",
                brand="Yamaha",
                model="MG16XU",
                category="Console",
                application="Mixagem",
                tags=["analog"],
            )
        ]
    )

    result = api.find("Console")

    assert len(result) == 1
    assert result[0].model == "MG16XU"


def test_everything_is_accessed_only_through_api(knowledge):
    """
    Teste de integração do M1.10.

    Toda a utilização ocorre exclusivamente pela KnowledgeAPI,
    simulando o comportamento dos futuros motores consumidores.
    """

    assert knowledge.is_loaded()

    knowledge.search(SearchQuery(brand="Shure"))
    knowledge.find("Speaker")
    knowledge.get("3")
    knowledge.list_brands()
    knowledge.list_models()
    knowledge.list_categories()
    knowledge.list_applications()
    knowledge.list_tags()
    knowledge.statistics()

    assert True


def test_repr(knowledge):
    assert "KnowledgeAPI" in repr(knowledge)


