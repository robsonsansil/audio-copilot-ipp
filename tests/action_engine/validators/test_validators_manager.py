"""
Testes do ValidatorManager.

Audio Copilot
Action Engine

M2.7 — Validators
"""

from __future__ import annotations

import pytest

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator
from src.action_engine.validators.validator_exception import ValidatorError
from src.action_engine.validators.validator_manager import ValidatorManager


class DummyValidator(Validator):
    """
    Validator utilizado nos testes.
    """

    def __init__(
        self,
        *,
        supports: bool = True,
        success: bool = True,
    ) -> None:
        self._supports = supports
        self._success = success

    def supports(self, plan: ActionPlan) -> bool:
        return self._supports

    def validate(self, plan: ActionPlan) -> ValidationResult:
        return ValidationResult(
            success=self._success,
            validator="DummyValidator",
            message="Validation executed.",
        )


class InvalidResultValidator(Validator):
    """
    Retorna um objeto inválido.
    """

    def supports(self, plan: ActionPlan) -> bool:
        return True

    def validate(self, plan: ActionPlan):
        return object()


def test_manager_starts_empty() -> None:
    """
    Um ValidatorManager recém-criado deve iniciar vazio.
    """
    manager = ValidatorManager()

    assert len(manager) == 0
    assert manager.validators == ()


def test_register_validator() -> None:
    """
    Deve registrar Validators.
    """
    manager = ValidatorManager()

    validator = DummyValidator()

    manager.register(validator)

    assert len(manager) == 1
    assert manager.validators == (validator,)


def test_register_invalid_validator() -> None:
    """
    Objetos inválidos devem gerar exceção.
    """
    manager = ValidatorManager()

    with pytest.raises(ValidatorError):
        manager.register(object())  # type: ignore[arg-type]


def test_unregister_validator() -> None:
    """
    Deve remover Validators registrados.
    """
    manager = ValidatorManager()

    validator = DummyValidator()

    manager.register(validator)

    assert manager.unregister(validator) is True
    assert len(manager) == 0


def test_unregister_unknown_validator_returns_false() -> None:
    """
    Remover Validator inexistente deve retornar False.
    """
    manager = ValidatorManager()

    validator = DummyValidator()

    assert manager.unregister(validator) is False


def test_clear_removes_all_validators() -> None:
    """
    clear() deve remover todos os Validators.
    """
    manager = ValidatorManager(
        [
            DummyValidator(),
            DummyValidator(),
        ]
    )

    manager.clear()

    assert len(manager) == 0


def test_validate_executes_supported_validators() -> None:
    """
    Deve executar todos os Validators compatíveis.
    """
    manager = ValidatorManager(
        [
            DummyValidator(),
            DummyValidator(),
        ]
    )

    results = manager.validate(ActionPlan())

    assert len(results) == 2

    assert all(
        isinstance(result, ValidationResult)
        for result in results
    )


def test_validate_ignores_unsupported_validators() -> None:
    """
    Validators incompatíveis não devem ser executados.
    """
    manager = ValidatorManager(
        [
            DummyValidator(supports=False),
            DummyValidator(),
        ]
    )

    results = manager.validate(ActionPlan())

    assert len(results) == 1


def test_validate_accepts_failed_results() -> None:
    """
    Resultados de falha fazem parte da consolidação.
    """
    manager = ValidatorManager(
        [
            DummyValidator(success=True),
            DummyValidator(success=False),
        ]
    )

    results = manager.validate(ActionPlan())

    assert len(results) == 2
    assert results[0].success is True
    assert results[1].success is False


def test_validate_invalid_result_raises_exception() -> None:
    """
    Validators que retornam objetos inválidos devem gerar exceção.
    """
    manager = ValidatorManager(
        [
            InvalidResultValidator(),
        ]
    )

    with pytest.raises(ValidatorError):
        manager.validate(ActionPlan())


def test_repr_contains_number_of_validators() -> None:
    """
    __repr__ deve informar a quantidade de Validators registrados.
    """
    manager = ValidatorManager(
        [
            DummyValidator(),
            DummyValidator(),
        ]
    )

    representation = repr(manager)

    assert "ValidatorManager" in representation
    assert "validators=2" in representation


