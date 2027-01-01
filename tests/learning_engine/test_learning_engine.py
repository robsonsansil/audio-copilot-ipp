"""
test_learning_engine.py

Testes unitários para LearningEngine.
"""

from __future__ import annotations

from src.learning_engine.learning_engine import LearningEngine
from src.learning_engine.learning_record import LearningRecord


def create_record() -> LearningRecord:
    """
    Cria um LearningRecord válido para reutilização nos testes.
    """
    return LearningRecord(
        category="operator",
        key="preferred_gain",
        value="-3 dB",
    )


def test_create_learning_engine() -> None:
    """
    Deve criar corretamente um LearningEngine.
    """
    engine = LearningEngine()

    assert engine.records == []
    assert len(engine) == 0


def test_add_learning_record() -> None:
    """
    Deve adicionar um LearningRecord ao mecanismo.
    """
    engine = LearningEngine()
    record = create_record()

    engine.add(record)

    assert len(engine) == 1
    assert engine.records == [record]


def test_add_multiple_learning_records() -> None:
    """
    Deve permitir adicionar múltiplos registros.
    """
    engine = LearningEngine()

    record1 = LearningRecord(
        category="operator",
        key="preferred_gain",
        value="-3 dB",
    )

    record2 = LearningRecord(
        category="room",
        key="reverb",
        value="low",
    )

    engine.add(record1)
    engine.add(record2)

    assert len(engine) == 2
    assert engine.records == [
        record1,
        record2,
    ]


def test_clear_learning_records() -> None:
    """
    Deve remover todos os registros armazenados.
    """
    engine = LearningEngine()

    engine.add(create_record())
    engine.add(create_record())

    assert len(engine) == 2

    engine.clear()

    assert len(engine) == 0
    assert engine.records == []


def test_records_property_returns_internal_list() -> None:
    """
    A propriedade records deve retornar a lista de registros.
    """
    engine = LearningEngine()

    assert isinstance(engine.records, list)


def test_len_returns_number_of_records() -> None:
    """
    __len__ deve retornar a quantidade de registros.
    """
    engine = LearningEngine()

    assert len(engine) == 0

    engine.add(create_record())

    assert len(engine) == 1

    engine.add(create_record())

    assert len(engine) == 2


