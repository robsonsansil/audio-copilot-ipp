from dataclasses import FrozenInstanceError

import pytest

from knowledge_engine.search_statistics import SearchStatistics


def test_create_statistics():
    stats = SearchStatistics(
        search_count=10,
        last_result_count=5,
    )

    assert stats.search_count == 10
    assert stats.last_result_count == 5


def test_empty_statistics():
    stats = SearchStatistics(
        search_count=0,
        last_result_count=0,
    )

    assert stats.search_count == 0
    assert stats.last_result_count == 0


def test_statistics_is_frozen():
    stats = SearchStatistics(
        search_count=1,
        last_result_count=2,
    )

    with pytest.raises(FrozenInstanceError):
        stats.search_count = 100


def test_repr():
    stats = SearchStatistics(
        search_count=3,
        last_result_count=7,
    )

    text = repr(stats)

    assert "SearchStatistics" in text
    assert "search_count=3" in text
    assert "last_result_count=7" in text


