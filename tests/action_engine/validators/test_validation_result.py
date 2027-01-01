"""
Audio Copilot
Action Engine - Tests

M2.7 — Validators

Testes unitários para ValidationResult.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.action_engine.validators.validation_result import ValidationResult


def test_validation_result_default_values() -> None:
    """
    Deve criar um ValidationResult utilizando os valores padrão.
    """
    result = ValidationResult(
        success=True,
        validator="ParameterValidator",
        message="Validation passed.",
    )

    assert result.success is True
    assert result.validator == "ParameterValidator"
    assert result.message == "Validation passed."
    assert result.code == ""
    assert result.severity == "INFO"
    assert result.details is None


def test_validation_result_custom_values() -> None:
    """
    Deve permitir a criação com todos os atributos preenchidos.
    """
    details = {
        "channel": 5,
        "parameter": "GAIN",
    }

    result = ValidationResult(
        success=False,
        validator="LimitValidator",
        message="Gain exceeds maximum allowed.",
        code="GAIN_LIMIT",
        severity="ERROR",
        details=details,
    )

    assert result.success is False
    assert result.validator == "LimitValidator"
    assert result.message == "Gain exceeds maximum allowed."
    assert result.code == "GAIN_LIMIT"
    assert result.severity == "ERROR"
    assert result.details == details


def test_validation_result_is_frozen() -> None:
    """
    ValidationResult deve ser imutável.
    """
    result = ValidationResult(
        success=True,
        validator="PermissionValidator",
        message="OK",
    )

    with pytest.raises(FrozenInstanceError):
        result.message = "Changed"


def test_validation_result_repr_contains_main_information() -> None:
    """
    __repr__ deve conter as principais informações do resultado.
    """
    result = ValidationResult(
        success=False,
        validator="ProtectedChannelValidator",
        message="Protected channel.",
        code="PROTECTED_CHANNEL",
        severity="CRITICAL",
    )

    representation = repr(result)

    assert "ValidationResult(" in representation
    assert "success=False" in representation
    assert "ProtectedChannelValidator" in representation
    assert "PROTECTED_CHANNEL" in representation
    assert "CRITICAL" in representation


@pytest.mark.parametrize(
    ("severity", "code"),
    [
        ("INFO", "INFO_CODE"),
        ("WARNING", "WARN_CODE"),
        ("ERROR", "ERROR_CODE"),
        ("CRITICAL", "CRITICAL_CODE"),
    ],
)
def test_validation_result_accepts_all_severities(
    severity: str,
    code: str,
) -> None:
    """
    Deve aceitar todos os níveis oficiais de severidade.
    """
    result = ValidationResult(
        success=False,
        validator="Validator",
        message="Message",
        code=code,
        severity=severity,
    )

    assert result.severity == severity
    assert result.code == code


def test_validation_result_details_are_independent() -> None:
    """
    Details deve armazenar corretamente estruturas arbitrárias.
    """
    details = {
        "channel": 7,
        "parameter": "EQ",
        "frequency": 3150,
        "gain": -3,
    }

    result = ValidationResult(
        success=True,
        validator="ParameterValidator",
        message="OK",
        details=details,
    )

    assert result.details == details


