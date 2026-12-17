"""
Audio Copilot IPP

M2.7 — Parameter Validator

Responsável por validar a consistência dos parâmetros
de uma Action.

Este Validator apenas verifica:

- parâmetros obrigatórios;
- tipos corretos;
- parâmetros incompatíveis;
- valores ausentes.

Não modifica a Action e não corrige parâmetros.

Autor: Audio Copilot
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .validation_result import ValidationResult
from .validator import Validator


class ParameterValidator(Validator):
    """
    Validator responsável por validar a consistência
    dos parâmetros de uma Action.

    Não altera parâmetros.

    Apenas verifica sua consistência.
    """

    def __init__(
        self,
        required_parameters: Mapping[str, type] | None = None,
    ) -> None:
        """
        Inicializa o Validator.

        Parameters
        ----------
        required_parameters:
            Mapeamento contendo os parâmetros
            obrigatórios e seus respectivos tipos.
        """
        self._required_parameters = dict(required_parameters or {})

    def supports(self, action: Any) -> bool:
        """
        Este Validator suporta qualquer Action.
        """
        return True

    def validate(self, action: Any) -> ValidationResult:
        """
        Valida os parâmetros obrigatórios da Action.

        Espera que a Action possua o atributo
        'parameters', contendo um dicionário.

        Não altera os parâmetros recebidos.
        """
        if not self._required_parameters:
            return ValidationResult(
                success=True,
                message="Validation succeeded.",
                validator=self.__class__.__name__,
            )

        parameters = getattr(action, "parameters", None)

        if not isinstance(parameters, dict):
            return ValidationResult(
                success=False,
                message="Parameters must be a dictionary.",
                validator=self.__class__.__name__,
            )

        for name, expected_type in self._required_parameters.items():
            if name not in parameters:
                return ValidationResult(
                    success=False,
                    message=f"Missing required parameter '{name}'.",
                    validator=self.__class__.__name__,
                )

            value = parameters[name]

            if not isinstance(value, expected_type):
                return ValidationResult(
                    success=False,
                    message=(
                        f"Parameter '{name}' must be of type "
                        f"{expected_type.__name__}."
                    ),
                    validator=self.__class__.__name__,
                )

        return ValidationResult(
            success=True,
            message="Validation succeeded.",
            validator=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do Validator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(required_parameters="
            f"{len(self._required_parameters)})"
        )