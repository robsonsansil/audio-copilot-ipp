"""
Testes do IndexEngine.
"""

from src.knowledge_engine.index_engine import IndexEngine


def test_engine_creates_all_indexes():
    engine = IndexEngine()

    assert engine.brand_index is not None
    assert engine.model_index is not None
    assert engine.category_index is not None
    assert engine.application_index is not None
    assert engine.tag_index is not None
    assert engine.attribute_index is not None


def test_engine_creates_builder():
    engine = IndexEngine()

    assert engine.builder is not None


def test_engine_creates_statistics():
    engine = IndexEngine()

    assert engine.statistics is not None


def test_engine_clear():
    engine = IndexEngine()

    engine.clear()

    assert engine.brand_index.count_keys() == 0
    assert engine.model_index.count_keys() == 0
    assert engine.category_index.count_keys() == 0
    assert engine.application_index.count_keys() == 0
    assert engine.tag_index.count_keys() == 0
    assert engine.attribute_index.count_keys() == 0


def test_repr():
    engine = IndexEngine()

    text = repr(engine)

    assert "IndexEngine" in text


