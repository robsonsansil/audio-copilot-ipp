from dataclasses import FrozenInstanceError

import pytest

from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.search_result import SearchResult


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


def test_create_empty_result():
    result = SearchResult(
        entries=[],
        count=0,
    )

    assert result.entries == []
    assert result.count == 0


def test_create_result_with_entries():
    e1 = create_entry("1")
    e2 = create_entry("2", model="Beta58A")

    result = SearchResult(
        entries=[e1, e2],
        count=2,
    )

    assert result.entries == [e1, e2]
    assert result.count == 2


def test_result_is_frozen():
    result = SearchResult(
        entries=[],
        count=0,
    )

    with pytest.raises(FrozenInstanceError):
        result.count = 10


def test_repr():
    result = SearchResult(
        entries=[],
        count=3,
    )

    text = repr(result)

    assert "SearchResult" in text
    assert "count=3" in text


