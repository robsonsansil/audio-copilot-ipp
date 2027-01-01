"""
test_learning_record.py

Testes unitários para LearningRecord.
"""

from __future__ import annotations

import pytest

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


def test_create_learning_record() -> None:
    """
    Deve criar corretamente um LearningRecord.
    """
    record = create_record()

    assert record.category == "operator"
    assert record.key == "preferred_gain"
    assert record.value == "-3 dB"


def test_strip_fields() -> None:
    """
    Deve remover espaços em branco dos campos.
    """
    record = LearningRecord(
        category=" operator ",
        key=" preferred_gain ",
        value=" -3 dB ",
    )

    assert record.category == "operator"
    assert record.key == "preferred_gain"
    assert record.value == "-3 dB"


@pytest.mark.parametrize(
    "category",
    [
        "",
        "   ",
    ],
)
def test_invalid_category(category: str) -> None:
    """
    Deve rejeitar categorias vazias.
    """
    with pytest.raises(
        ValueError,
        match="Category cannot be empty.",
    ):
        LearningRecord(
            category=category,
            key="preferred_gain",
            value="-3 dB",
        )


@pytest.mark.parametrize(
    "key",
    [
        "",
        "   ",
    ],
)
def test_invalid_key(key: str) -> None:
    """
    Deve rejeitar chaves vazias.
    """
    with pytest.raises(
        ValueError,
        match="Key cannot be empty.",
    ):
        LearningRecord(
            category="operator",
            key=key,
            value="-3 dB",
        )


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
    ],
)
def test_invalid_value(value: str) -> None:
    """
    Deve rejeitar valores vazios.
    """
    with pytest.raises(
        ValueError,
        match="Value cannot be empty.",
    ):
        LearningRecord(
            category="operator",
            key="preferred_gain",
            value=value,
        )


def test_learning_record_equality() -> None:
    """
    Dois LearningRecord com os mesmos dados devem ser iguais.
    """
    record1 = create_record()
    record2 = create_record()

    assert record1 == record2


def test_learning_record_repr() -> None:
    """
    A representação textual deve conter os principais atributos.
    """
    record = create_record()

    representation = repr(record)

    assert "LearningRecord" in representation
    assert "operator" in representation
    assert "preferred_gain" in representation
    assert "-3 dB" in representation


