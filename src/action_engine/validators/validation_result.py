"""
Audio Copilot IPP
Action Engine - M2.7 Validators

validation_result.py

Define o modelo oficial do resultado de validação utilizado
pela camada de Validators.

O ValidationResult representa exclusivamente um objeto de
dados (DTO), sem qualquer regra de negócio associada.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """
    Representa o resultado oficial de uma validação.

    Um ValidationResult informa se a validação foi bem-sucedida,
    qual Validator produziu o resultado e uma mensagem
    descritiva.

    Esta classe contém apenas dados e não implementa
    qualquer regra de negócio.
    """

    success: bool
    validator: str
    message: str
    details: Any | None = None

    def __repr__(self) -> str:
        """
        Retorna uma representação textual do ValidationResult.
        """
        return (
            "ValidationResult("
            f"success={self.success!r}, "
            f"validator={self.validator!r}, "
            f"message={self.message!r})"
        )