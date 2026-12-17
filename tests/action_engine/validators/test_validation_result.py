"""
Audio Copilot IPP
Action Engine - M2.7 Validators

test_validation_result.py

Testes unitários para ValidationResult.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.action_engine.validators.validation_result import ValidationResult


def test_create_validation_result() -> None:
    """
    Deve criar um ValidationResult corretamente.
    """
    result = ValidationResult(
        success=True,
        validator="LimitValidator",
        message="Validation succeeded.",
    )

    assert result.success is True
    assert result.validator == "LimitValidator"
    assert result.message == "Validation succeeded."
    assert result.details is None


def test_preserve_details_reference() -> None:
    """
    Deve preservar a referência do objeto details.
    """
    details = {
        "parameter": "gain",
        "value": 20.0,
    }

    result = ValidationResult(
        success=False,
        validator="LimitValidator",
        message="Invalid gain.",
        details=details,
    )

    assert result.details is details


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    result = ValidationResult(
        success=True,
        validator="PermissionValidator",
        message="Permission granted.",
    )

    representation = repr(result)

    assert "ValidationResult" in representation
    assert "success=True" in representation
    assert "PermissionValidator" in representation
    assert "Permission granted." in representation


def test_dataclass_is_frozen() -> None:
    """
    Deve ser imutável.
    """
    result = ValidationResult(
        success=True,
        validator="Validator",
        message="OK",
    )

    with pytest.raises(FrozenInstanceError):
        result.message = "Changed"