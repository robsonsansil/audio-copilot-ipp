"""
Audio Copilot
Action Engine - ProtectedChannelValidator

M2.7 — Validators

Testes unitários do ProtectedChannelValidator.

Valida exclusivamente o comportamento esperado do Validator
responsável por impedir alterações em canais protegidos.

O Validator apenas verifica se o canal informado pertence à lista de
canais protegidos.

Nenhum teste realiza integração com o Safety Engine,
Action Engine, Drivers ou Consoles.
"""

from __future__ import annotations

import pytest

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.protected_channel_validator import (
    ProtectedChannelValidator,
)


class DummyPlan(ActionPlan):
    """
    ActionPlan utilizado para testes.

    Permite adicionar dinamicamente o atributo ``channel``.
    """

    __slots__ = ("channel",)


def test_supports_returns_true() -> None:
    """
    O Validator deve suportar qualquer ActionPlan.
    """
    validator = ProtectedChannelValidator()

    assert validator.supports(ActionPlan()) is True


def test_validate_without_configured_channels() -> None:
    """
    Sem canais protegidos configurados toda validação deve ser aprovada.
    """
    validator = ProtectedChannelValidator()

    result = validator.validate(ActionPlan())

    assert result.success is True
    assert result.validator == "ProtectedChannelValidator"
    assert result.message == "Channel validation succeeded."
    assert result.code == "CHANNEL_OK"
    assert result.severity == "INFO"


def test_validate_protected_channel() -> None:
    """
    Deve rejeitar canais protegidos.
    """
    validator = ProtectedChannelValidator(
        protected_channels={1, 2, 3},
    )

    plan = DummyPlan()
    object.__setattr__(plan, "channel", 2)

    result = validator.validate(plan)

    assert result.success is False
    assert result.validator == "ProtectedChannelValidator"
    assert result.code == "CHANNEL_PROTECTED"
    assert result.severity == "ERROR"
    assert "protected" in result.message.lower()


def test_validate_allowed_channel() -> None:
    """
    Deve aceitar canais não protegidos.
    """
    validator = ProtectedChannelValidator(
        protected_channels={1, 2, 3},
    )

    plan = DummyPlan()
    object.__setattr__(plan, "channel", 10)

    result = validator.validate(plan)

    assert result.success is True
    assert result.validator == "ProtectedChannelValidator"
    assert result.message == "Channel validation succeeded."
    assert result.code == "CHANNEL_OK"
    assert result.severity == "INFO"


def test_validate_missing_channel() -> None:
    """
    Quando o plano não possuir atributo channel o valor None deve ser
    considerado, resultando em aprovação.
    """
    validator = ProtectedChannelValidator(
        protected_channels={1, 2},
    )

    result = validator.validate(ActionPlan())

    assert result.success is True
    assert result.code == "CHANNEL_OK"
    assert result.severity == "INFO"


def test_repr_contains_number_of_channels() -> None:
    """
    O __repr__ deve informar a quantidade de canais protegidos.
    """
    validator = ProtectedChannelValidator(
        protected_channels={1, 2, 3, 4},
    )

    representation = repr(validator)

    assert "ProtectedChannelValidator" in representation
    assert "protected_channels=4" in representation


