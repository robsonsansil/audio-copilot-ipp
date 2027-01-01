"""
Testes para priority.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.decision_engine.priority import Priority


def test_priority_values() -> None:
    """
    Verifica os valores padrão das prioridades.
    """

    assert Priority.low().value == 10
    assert Priority.medium().value == 50
    assert Priority.high().value == 90
    assert Priority.critical().value == 100


def test_priority_ordering() -> None:
    """
    Prioridades devem ser comparáveis.
    """

    assert Priority.low() < Priority.medium()
    assert Priority.medium() < Priority.high()
    assert Priority.high() < Priority.critical()


def test_priority_ordering_reverse() -> None:
    """
    Comparação inversa.
    """

    assert Priority.critical() > Priority.high()
    assert Priority.high() > Priority.medium()
    assert Priority.medium() > Priority.low()


def test_priority_equality() -> None:
    """
    Objetos equivalentes devem ser iguais.
    """

    assert Priority.high() == Priority.high()
    assert Priority.low() == Priority.low()


def test_priority_inequality() -> None:
    """
    Objetos diferentes não podem ser iguais.
    """

    assert Priority.low() != Priority.high()


def test_priority_hashable() -> None:
    """
    Priority deve ser hashable.
    """

    values = {
        Priority.low(),
        Priority.medium(),
        Priority.high(),
        Priority.critical(),
    }

    assert len(values) == 4


def test_is_low_property() -> None:
    """
    Verifica propriedade is_low.
    """

    assert Priority.low().is_low
    assert not Priority.medium().is_low
    assert not Priority.high().is_low


def test_is_medium_property() -> None:
    """
    Verifica propriedade is_medium.
    """

    assert Priority.medium().is_medium
    assert not Priority.low().is_medium
    assert not Priority.high().is_medium


def test_is_high_property() -> None:
    """
    Verifica propriedade is_high.
    """

    assert Priority.high().is_high
    assert Priority.critical().is_high
    assert not Priority.medium().is_high


def test_string_conversion() -> None:
    """
    Conversão para string.
    """

    assert str(Priority.low()) == "10"
    assert str(Priority.medium()) == "50"
    assert str(Priority.high()) == "90"
    assert str(Priority.critical()) == "100"


def test_integer_conversion() -> None:
    """
    Conversão para inteiro.
    """

    assert int(Priority.low()) == 10
    assert int(Priority.medium()) == 50
    assert int(Priority.high()) == 90
    assert int(Priority.critical()) == 100


def test_negative_priority_raises_value_error() -> None:
    """
    Prioridades negativas não são permitidas.
    """

    with pytest.raises(ValueError):
        Priority(-1)


def test_priority_is_immutable() -> None:
    """
    Priority deve ser imutável.
    """

    priority = Priority.high()

    with pytest.raises(FrozenInstanceError):
        priority.value = 0


