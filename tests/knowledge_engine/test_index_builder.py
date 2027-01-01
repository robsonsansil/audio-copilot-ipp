"""
Testes do IndexBuilder.
"""

from src.knowledge_engine.index_builder import IndexBuilder
from src.knowledge_engine.index_engine import IndexEngine
from src.knowledge_engine.index_entry import IndexEntry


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


def test_build_empty():
    engine = IndexEngine()
    builder = IndexBuilder(engine)

    builder.build([])

    assert engine.brand_index.count_keys() == 0
    assert engine.model_index.count_keys() == 0
    assert engine.category_index.count_keys() == 0
    assert engine.application_index.count_keys() == 0
    assert engine.tag_index.count_keys() == 0
    assert engine.attribute_index.count_keys() == 0


def test_build_one_entry():
    engine = IndexEngine()
    builder = IndexBuilder(engine)

    entries = [
        create_entry("1", "Shure", "SM58"),
    ]

    builder.build(entries)

    assert engine.brand_index.count_keys() == 1
    assert engine.model_index.count_keys() == 1
    assert engine.category_index.count_keys() == 1
    assert engine.application_index.count_keys() == 1
    assert engine.tag_index.count_keys() == 2
    assert engine.attribute_index.count_keys() == 2


def test_build_multiple_entries():
    engine = IndexEngine()
    builder = IndexBuilder(engine)

    entries = [
        create_entry("1", "Shure", "SM58"),
        create_entry("2", "AKG", "D5"),
    ]

    builder.build(entries)

    assert engine.brand_index.count_keys() == 2
    assert engine.model_index.count_keys() == 2
    assert engine.category_index.count_keys() == 1
    assert engine.application_index.count_keys() == 1
    assert engine.tag_index.count_keys() == 2
    assert engine.attribute_index.count_keys() == 2


def test_build_replaces_previous_indexes():
    engine = IndexEngine()
    builder = IndexBuilder(engine)

    builder.build([
        create_entry("1", "Shure", "SM58"),
    ])

    builder.build([
        create_entry("2", "AKG", "D5"),
    ])

    assert engine.brand_index.find("Shure") == []
    assert len(engine.brand_index.find("AKG")) == 1


def test_repr():
    engine = IndexEngine()
    builder = IndexBuilder(engine)

    assert "IndexBuilder" in repr(builder)


