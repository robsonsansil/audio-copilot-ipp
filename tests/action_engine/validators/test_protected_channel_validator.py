"""
Testes do ProtectedChannelValidator.

Audio Copilot IPP

M2.7 — Validators
"""

from __future__ import annotations

from src.action_engine.validators.protected_channel_validator import (
    ProtectedChannelValidator,
)
from src.action_engine.validators.validation_result import ValidationResult


class FakeAction:
    """
    Action utilizada nos testes.
    """

    def __init__(self, channel: int | str | None = None) -> None:
        self.channel = channel


def test_create_protected_channel_validator() -> None:
    """
    Deve criar um ProtectedChannelValidator.
    """
    validator = ProtectedChannelValidator()

    assert isinstance(validator, ProtectedChannelValidator)


def test_supports_method() -> None:
    """
    Deve suportar qualquer Action.
    """
    validator = ProtectedChannelValidator()

    assert validator.supports(FakeAction()) is True


def test_validate_without_protected_channels() -> None:
    """
    Sem canais protegidos configurados toda Action é válida.
    """
    validator = ProtectedChannelValidator()

    result = validator.validate(FakeAction(channel=1))

    assert isinstance(result, ValidationResult)
    assert result.success is True
    assert result.message == "Validation succeeded."
    assert result.validator == "ProtectedChannelValidator"


def test_validate_allowed_channel() -> None:
    """
    Deve permitir canal não protegido.
    """
    validator = ProtectedChannelValidator(
        protected_channels={
            1,
            2,
            "MASTER",
        }
    )

    result = validator.validate(FakeAction(channel=5))

    assert result.success is True
    assert result.message == "Validation succeeded."
    assert result.validator == "ProtectedChannelValidator"


def test_validate_protected_channel() -> None:
    """
    Deve bloquear canal protegido.
    """
    validator = ProtectedChannelValidator(
        protected_channels={
            1,
            2,
            "MASTER",
        }
    )

    result = validator.validate(FakeAction(channel="MASTER"))

    assert result.success is False
    assert result.message == "Channel 'MASTER' is protected."
    assert result.validator == "ProtectedChannelValidator"


def test_preserve_action_reference() -> None:
    """
    Não deve modificar a Action recebida.
    """
    validator = ProtectedChannelValidator(
        protected_channels={1}
    )

    action = FakeAction(channel=2)
    original = action

    validator.validate(action)

    assert action is original


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    validator = ProtectedChannelValidator(
        protected_channels={
            1,
            2,
            "MASTER",
        }
    )

    representation = repr(validator)

    assert "ProtectedChannelValidator" in representation
    assert "protected_channels=3" in representation