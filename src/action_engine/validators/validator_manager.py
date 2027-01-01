"""
Audio Copilot
Action Engine - ValidatorManager

M2.7 — Validators

Implementa o gerenciador oficial dos Validators do Action Engine.

O ValidatorManager é responsável exclusivamente por coordenar a
execução dos Validators registrados e consolidar seus resultados.

Ele não executa Actions, não toma decisões sobre aprovação ou rejeição
de um ActionPlan e não possui conhecimento sobre o Safety Engine,
Drivers ou Consoles.

A decisão final sobre permitir ou não a execução do plano pertence ao
Safety Engine.
"""

from __future__ import annotations

from typing import Iterable

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator
from src.action_engine.validators.validator_exception import ValidatorError


class ValidatorManager:
    """
    Gerenciador oficial dos Validators.

    O ValidatorManager coordena a execução dos Validators registrados e
    consolida todos os ValidationResults produzidos.

    Fluxo arquitetural:

        ActionPlan
             ↓
      ValidatorManager
             ↓
          Validator
             ↓
     ValidationResult(s)
             ↓
        Safety Engine
             ↓
        SafetyResult

    O ValidatorManager nunca interrompe a execução na primeira falha.
    Todos os Validators aplicáveis são executados para que o Safety
    Engine possua uma visão completa do plano.
    """

    def __init__(
        self,
        validators: Iterable[Validator] | None = None,
    ) -> None:
        """
        Inicializa o ValidatorManager.

        Parameters
        ----------
        validators:
            Coleção inicial de Validators.
        """
        self._validators: list[Validator] = []

        if validators is not None:
            for validator in validators:
                self.register(validator)

    @property
    def validators(self) -> tuple[Validator, ...]:
        """
        Retorna os Validators registrados.
        """
        return tuple(self._validators)

    def register(self, validator: Validator) -> None:
        """
        Registra um Validator.

        Parameters
        ----------
        validator:
            Validator a ser registrado.

        Raises
        ------
        ValidatorError
            Caso o objeto informado não seja um Validator.
        """
        if not isinstance(validator, Validator):
            raise ValidatorError("Invalid validator.")

        self._validators.append(validator)

    def unregister(self, validator: Validator) -> bool:
        """
        Remove um Validator.

        Parameters
        ----------
        validator:
            Validator a ser removido.

        Returns
        -------
        bool
            True quando removido.
            False caso não esteja registrado.
        """
        if validator in self._validators:
            self._validators.remove(validator)
            return True

        return False

    def clear(self) -> None:
        """
        Remove todos os Validators registrados.
        """
        self._validators.clear()

    def validate(
        self,
        plan: ActionPlan,
    ) -> tuple[ValidationResult, ...]:
        """
        Executa todos os Validators compatíveis com o ActionPlan.

        Parameters
        ----------
        plan:
            Plano de execução.

        Returns
        -------
        tuple[ValidationResult, ...]
            Todos os resultados produzidos pelos Validators.

        Raises
        ------
        ValidatorError
            Caso algum Validator produza um resultado inválido.
        """
        results: list[ValidationResult] = []

        for validator in self._validators:

            if not validator.supports(plan):
                continue

            result = validator.validate(plan)

            if not isinstance(result, ValidationResult):
                raise ValidatorError(
                    "Validator returned an invalid ValidationResult."
                )

            results.append(result)

        return tuple(results)

    def __len__(self) -> int:
        """
        Retorna a quantidade de Validators registrados.
        """
        return len(self._validators)

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ValidatorManager.
        """
        return (
            "ValidatorManager("
            f"validators={len(self._validators)})"
        )

