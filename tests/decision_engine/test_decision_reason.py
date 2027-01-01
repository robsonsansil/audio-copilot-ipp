"""
Testes para decision_reason.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.decision_engine.decision_reason import DecisionReason


def test_reason_stores_values() -> None:
    """
    Verifica se os valores são armazenados corretamente.
    """

    reason = DecisionReason(
        title="Microfone saturado",
        description="O ganho excedeu o limite permitido.",
    )

    assert reason.title == "Microfone saturado"
    assert reason.description == "O ganho excedeu o limite permitido."


def test_has_description_true() -> None:
    """
    Deve indicar quando existe descrição.
    """

    reason = DecisionReason(
        title="Título",
        description="Descrição",
    )

    assert reason.has_description


def test_has_description_false_when_empty() -> None:
    """
    Deve retornar False para descrição vazia.
    """

    reason = DecisionReason(
        title="Título",
        description="",
    )

    assert not reason.has_description


def test_has_description_false_when_blank() -> None:
    """
    Deve retornar False quando a descrição contém apenas espaços.
    """

    reason = DecisionReason(
        title="Título",
        description="     ",
    )

    assert not reason.has_description


def test_string_with_description() -> None:
    """
    Conversão para string com descrição.
    """

    reason = DecisionReason(
        title="Mute",
        description="Canal em feedback.",
    )

    assert str(reason) == "Mute: Canal em feedback."


def test_string_without_description() -> None:
    """
    Conversão para string sem descrição.
    """

    reason = DecisionReason(title="Mute")

    assert str(reason) == "Mute"


def test_reason_is_immutable() -> None:
    """
    DecisionReason deve ser imutável.
    """

    reason = DecisionReason("Título", "Descrição")

    with pytest.raises(FrozenInstanceError):
        reason.title = "Novo título"


def test_reason_is_hashable() -> None:
    """
    DecisionReason deve ser hashable.
    """

    values = {
        DecisionReason("A"),
        DecisionReason("B"),
        DecisionReason("C"),
    }

    assert len(values) == 3


def test_reason_equality() -> None:
    """
    Objetos com o mesmo conteúdo devem ser iguais.
    """

    reason1 = DecisionReason(
        title="Mute",
        description="Feedback",
    )

    reason2 = DecisionReason(
        title="Mute",
        description="Feedback",
    )

    assert reason1 == reason2


def test_reason_inequality() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """

    reason1 = DecisionReason(
        title="Mute",
        description="Feedback",
    )

    reason2 = DecisionReason(
        title="Gain",
        description="Sinal baixo",
    )

    assert reason1 != reason2


