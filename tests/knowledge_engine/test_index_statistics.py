"""
Testes do IndexStatistics.
"""

from src.knowledge_engine.index_engine import IndexEngine
from src.knowledge_engine.index_entry import IndexEntry
from src.knowledge_engine.index_statistics import IndexStatistics


def create_entry(
    entry_id: str,
    brand: str,
    model: str,
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand=brand,
        model=model,
        category="Microfone",
        application="Vocal",
        tags=["dynamic", "vocal"],
        attributes={
            "polar_pattern": "Cardioid",
            "phantom": False,
        },
    )


def test_empty_statistics():
    engine = IndexEngine()
    stats = IndexStatistics(engine)

    assert stats.brand_count == 0
    assert stats.model_count == 0
    assert stats.category_count == 0
    assert stats.application_count == 0
    assert stats.tag_count == 0
    assert stats.attribute_count == 0
    assert stats.entry_count == 0


def test_statistics_after_build():
    engine = IndexEngine()

    entries = [
        create_entry("1", "Shure", "SM58"),
        create_entry("2", "AKG", "D5"),
    ]

    engine.builder.build(entries)

    stats = IndexStatistics(engine)

    assert stats.brand_count == 2
    assert stats.model_count == 2
    assert stats.category_count == 1
    assert stats.application_count == 1
    assert stats.tag_count == 2
    assert stats.attribute_count == 2
    assert stats.entry_count == 2


def test_as_dict():
    engine = IndexEngine()

    engine.builder.build([
        create_entry("1", "Shure", "SM58"),
    ])

    stats = IndexStatistics(engine)

    assert stats.as_dict() == {
        "brand_count": 1,
        "model_count": 1,
        "category_count": 1,
        "application_count": 1,
        "tag_count": 2,
        "attribute_count": 2,
        "entry_count": 1,
    }


def test_repr():
    engine = IndexEngine()

    stats = IndexStatistics(engine)

    assert "IndexStatistics" in repr(stats)


