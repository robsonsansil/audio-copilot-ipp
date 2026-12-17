"""
Audio Copilot IPP
Action Engine - M2.7 Validators

validator_manager.py

Implementa o gerenciador oficial dos Validators do Action Engine.

O ValidatorManager é responsável por executar todos os Validators
registrados, interrompendo o processo na primeira falha.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from typing import Iterable

from .validation_result import ValidationResult
from .validator import Validator
from .validator_exception import ValidatorError


class ValidatorManager:
    """
    Gerencia a execução dos Validators registrados.

    O ValidatorManager não executa Actions, não modifica objetos e
    apenas coordena a execução dos Validators especializados.
    """

    def __init__(self, validators: Iterable[Validator] | None = None) -> None:
        """
        Inicializa o ValidatorManager.

        Parameters
        ----------
        validators:
            Coleção de Validators registrados.
        """
        self._validators: list[Validator] = []

        if validators is not None:
            for validator in validators:
                if not isinstance(validator, Validator):
                    raise ValidatorError("Invalid validator.")
                self._validators.append(validator)

    def validate(self, action: object) -> ValidationResult:
        """
        Executa todos os Validators registrados.

        A execução é interrompida imediatamente na primeira falha.

        Parameters
        ----------
        action:
            Action a ser validada.

        Returns
        -------
        ValidationResult
            Resultado da validação.

        Raises
        ------
        ValidatorError
            Caso algum Validator inválido esteja registrado.
        """
        last_result: ValidationResult | None = None

        for validator in self._validators:

            if not isinstance(validator, Validator):
                raise ValidatorError("Invalid validator.")

            if not validator.supports(action):
                continue

            result = validator.validate(action)

            if not isinstance(result, ValidationResult):
                raise ValidatorError("Validator returned an invalid result.")

            if not result.success:
                return result

            last_result = result

        if last_result is None:
            return ValidationResult(
                success=True,
                message="No validators executed.",
                validator="ValidatorManager",
            )

        return last_result

    def __repr__(self) -> str:
        """
        Representação textual do ValidatorManager.
        """
        return f"ValidatorManager(validators={len(self._validators)})"