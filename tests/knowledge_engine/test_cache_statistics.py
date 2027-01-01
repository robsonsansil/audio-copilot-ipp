from dataclasses import FrozenInstanceError

import pytest

from knowledge_engine.cache_statistics import CacheStatistics


def test_create_statistics():
    stats = CacheStatistics(
        entry_count=10,
        loaded=True,
    )

    assert stats.entry_count == 10
    assert stats.loaded is True


def test_empty_statistics():
    stats = CacheStatistics(
        entry_count=0,
        loaded=False,
    )

    assert stats.entry_count == 0
    assert stats.loaded is False


def test_statistics_is_frozen():
    stats = CacheStatistics(
        entry_count=5,
        loaded=True,
    )

    with pytest.raises(FrozenInstanceError):
        stats.entry_count = 20


def test_repr():
    stats = CacheStatistics(
        entry_count=3,
        loaded=True,
    )

    text = repr(stats)

    assert "CacheStatistics" in text
    assert "entry_count=3" in text
    assert "loaded=True" in text


