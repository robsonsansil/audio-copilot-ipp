import pytest

from knowledge_engine.cache_engine import CacheEngine
from knowledge_engine.index_builder import IndexBuilder
from knowledge_engine.index_engine import IndexEngine
from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.search_engine import SearchEngine
from knowledge_engine.search_query import SearchQuery
from knowledge_engine.search_result import SearchResult


def create_entry(
    entry_id: str,
    brand: str,
    model: str,
    category: str,
    application: str,
    tags: list[str],
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand=brand,
        model=model,
        category=category,
        application=application,
        tags=tags,
        attributes={},
    )


@pytest.fixture
def engine():
    entries = [
        create_entry(
            "1",
            "Shure",
            "SM58",
            "Microfone",
            "Vocal",
            ["dynamic", "vocal"],
        ),
        create_entry(
            "2",
            "Shure",
            "Beta58A",
            "Microfone",
            "Vocal",
            ["dynamic"],
        ),
        create_entry(
            "3",
            "Yamaha",
            "DXR12",
            "Speaker",
            "PA",
            ["active"],
        ),
    ]

    cache = CacheEngine()
    cache.load(entries)

    index = IndexEngine()
    IndexBuilder(index).build(entries)

    return SearchEngine(cache, index)


def test_find_by_brand(engine):
    result = engine.find_by_brand("Shure")

    assert len(result) == 2


def test_find_by_model(engine):
    result = engine.find_by_model("SM58")

    assert len(result) == 1
    assert result[0].model == "SM58"


def test_find_by_category(engine):
    result = engine.find_by_category("Microfone")

    assert len(result) == 2


def test_find_by_application(engine):
    result = engine.find_by_application("Vocal")

    assert len(result) == 2


def test_find_by_tag(engine):
    result = engine.find_by_tag("dynamic")

    assert len(result) == 2


def test_find(engine):
    result = engine.find("Shure")

    assert len(result) == 2


def test_find_unknown():
    cache = CacheEngine()
    index = IndexEngine()

    engine = SearchEngine(cache, index)

    assert engine.find("abc") == []


def test_search_empty_query(engine):
    result = engine.search(SearchQuery())

    assert isinstance(result, SearchResult)
    assert result.count == 0
    assert result.entries == []


def test_search_by_brand(engine):
    result = engine.search(
        SearchQuery(
            brand="Shure",
        )
    )

    assert result.count == 2


def test_search_compound(engine):
    result = engine.search(
        SearchQuery(
            brand="Shure",
            category="Microfone",
            application="Vocal",
        )
    )

    assert result.count == 2


def test_find_similar(engine):
    sm58 = engine.find_by_model("SM58")[0]

    result = engine.find_similar(sm58)

    assert len(result) == 1
    assert result[0].model == "Beta58A"


def test_find_equivalent(engine):
    sm58 = engine.find_by_model("SM58")[0]

    result = engine.find_equivalent(sm58)

    assert len(result) == 1
    assert result[0].model == "Beta58A"


def test_statistics(engine):
    engine.find_by_brand("Shure")

    stats = engine.statistics

    assert stats.search_count >= 1
    assert stats.last_result_count == 2


def test_repr(engine):
    assert "SearchEngine" in repr(engine)


