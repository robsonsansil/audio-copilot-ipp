"""
test_safety_result.py

Testes unitários do módulo safety_result.py.
"""

from __future__ import annotations

import pytest

from src.safety_engine.safety_result import SafetyResult
from src.safety_engine.safety_rule import SafetyRule


def create_rule() -> SafetyRule:
    """
    Cria uma regra padrão para os testes.
    """
    return SafetyRule(
        name="Minimum Confidence",
    )


def test_create_allowed_result() -> None:
    """
    Deve criar um resultado aprovado.
    """
    result = SafetyResult(
        allowed=True,
        rule=create_rule(),
        message="Approved.",
    )

    assert result.allowed is True
    assert result.approved is True
    assert result.blocked is False
    assert result.message == "Approved."


def test_create_blocked_result() -> None:
    """
    Deve criar um resultado bloqueado.
    """
    result = SafetyResult(
        allowed=False,
        rule=create_rule(),
        message="Blocked.",
    )

    assert result.allowed is False
    assert result.approved is False
    assert result.blocked is True
    assert result.message == "Blocked."


def test_strip_message() -> None:
    """
    Deve remover espaços da mensagem.
    """
    result = SafetyResult(
        allowed=True,
        rule=create_rule(),
        message="   Approved.   ",
    )

    assert result.message == "Approved."


@pytest.mark.parametrize(
    "message",
    [
        "",
        "   ",
    ],
)
def test_invalid_message(
    message: str,
) -> None:
    """
    Não deve permitir mensagem vazia.
    """
    with pytest.raises(
        ValueError,
        match="Message cannot be empty.",
    ):
        SafetyResult(
            allowed=True,
            rule=create_rule(),
            message=message,
        )


def test_string_representation_allowed() -> None:
    """
    Deve retornar representação textual para resultado aprovado.
    """
    result = SafetyResult(
        allowed=True,
        rule=create_rule(),
        message="Approved.",
    )

    assert str(result) == (
        "APPROVED "
        "(rule=Minimum Confidence, "
        "message=Approved.)"
    )


def test_string_representation_blocked() -> None:
    """
    Deve retornar representação textual para resultado bloqueado.
    """
    result = SafetyResult(
        allowed=False,
        rule=create_rule(),
        message="Blocked.",
    )

    assert str(result) == (
        "BLOCKED "
        "(rule=Minimum Confidence, "
        "message=Blocked.)"
    )


def test_safety_result_equality() -> None:
    """
    Resultados iguais devem ser considerados iguais.
    """
    r1 = SafetyResult(
        allowed=True,
        rule=create_rule(),
        message="Approved.",
    )

    r2 = SafetyResult(
        allowed=True,
        rule=create_rule(),
        message="Approved.",
    )

    assert r1 == r2


def test_safety_result_repr() -> None:
    """
    Deve possuir representação padrão da dataclass.
    """
    result = SafetyResult(
        allowed=True,
        rule=create_rule(),
        message="Approved.",
    )

    representation = repr(result)

    assert "SafetyResult" in representation
    assert "allowed=True" in representation
    assert "Approved." in representation


