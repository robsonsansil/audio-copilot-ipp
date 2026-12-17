"""
Audio Copilot IPP

M2.7 — Operation Mode Validator

Responsável por validar se uma Action pode ser executada
no modo operacional atual.

Este Validator apenas verifica compatibilidade entre
Action e modo operacional.

Não altera a Action nem modifica o modo operacional.

Autor: Audio Copilot
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from .validation_result import ValidationResult
from .validator import Validator


class OperationModeValidator(Validator):
    """
    Validator responsável por validar o modo operacional.

    Exemplos:

    - culto;
    - ensaio;
    - manutenção;
    - gravação;
    - teste.

    Apenas verifica compatibilidade entre a Action
    e o modo operacional atual.
    """

    def __init__(
        self,
        allowed_modes: Iterable[str] | None = None,
    ) -> None:
        """
        Inicializa o Validator.

        Parameters
        ----------
        allowed_modes:
            Coleção contendo os modos operacionais
            permitidos.
        """
        self._allowed_modes = set(allowed_modes or [])

    def supports(self, action: Any) -> bool:
        """
        Este Validator suporta qualquer Action.
        """
        return True

    def validate(self, action: Any) -> ValidationResult:
        """
        Valida o modo operacional da Action.

        Espera que a Action possua o atributo
        'operation_mode'.

        Caso nenhum modo permitido tenha sido
        configurado, toda Action será considerada válida.
        """
        if not self._allowed_modes:
            return ValidationResult(
                success=True,
                message="Validation succeeded.",
                validator=self.__class__.__name__,
            )

        operation_mode = getattr(action, "operation_mode", None)

        if operation_mode in self._allowed_modes:
            return ValidationResult(
                success=True,
                message="Validation succeeded.",
                validator=self.__class__.__name__,
            )

        return ValidationResult(
            success=False,
            message=(
                f"Operation mode '{operation_mode}' is not allowed."
            ),
            validator=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do Validator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(allowed_modes={len(self._allowed_modes)})"
        )