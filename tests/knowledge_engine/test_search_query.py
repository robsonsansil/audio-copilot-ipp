from dataclasses import FrozenInstanceError

import pytest

from knowledge_engine.search_query import SearchQuery


def test_create_empty_query():
    query = SearchQuery()

    assert query.brand is None
    assert query.model is None
    assert query.category is None
    assert query.application is None
    assert query.tag is None


def test_create_complete_query():
    query = SearchQuery(
        brand="Shure",
        model="SM58",
        category="Microfone",
        application="Vocal",
        tag="dynamic",
    )

    assert query.brand == "Shure"
    assert query.model == "SM58"
    assert query.category == "Microfone"
    assert query.application == "Vocal"
    assert query.tag == "dynamic"


def test_query_is_frozen():
    query = SearchQuery(
        brand="Shure",
    )

    with pytest.raises(FrozenInstanceError):
        query.brand = "Sennheiser"


def test_repr():
    query = SearchQuery(
        brand="Shure",
        category="Microfone",
    )

    text = repr(query)

    assert "SearchQuery" in text
    assert "brand='Shure'" in text
    assert "category='Microfone'" in text


