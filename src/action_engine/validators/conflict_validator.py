"""
Audio Copilot IPP

M2.7 — Conflict Validator

Responsável por validar conflitos entre Actions.

Este Validator apenas identifica conflitos previamente
informados, não tenta resolvê-los.

Autor: Audio Copilot
"""

from __future__ import annotations

from typing import Any

from .validation_result import ValidationResult
from .validator import Validator


class ConflictValidator(Validator):
    """
    Validator responsável por detectar conflitos entre Actions.

    Exemplos:

    - alterações incompatíveis;
    - alteração simultânea do mesmo parâmetro;
    - ações mutuamente exclusivas.

    Não resolve conflitos.

    Apenas identifica sua existência.
    """

    def supports(self, action: Any) -> bool:
        """
        Este Validator suporta qualquer Action.
        """
        return True

    def validate(self, action: Any) -> ValidationResult:
        """
        Valida se existe conflito para a Action.

        Espera que a Action possua o atributo
        'has_conflict'.

        Caso o atributo não exista, assume que não
        há conflito.
        """
        has_conflict = getattr(action, "has_conflict", False)

        if has_conflict:
            return ValidationResult(
                success=False,
                message="Conflict detected.",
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
        return f"{self.__class__.__name__}()"