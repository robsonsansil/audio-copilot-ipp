"""
Audio Copilot
Knowledge Engine

Validation Error

Representa um erro encontrado durante a validação da Biblioteca Oficial.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ValidationError:
    """
    Representa um erro de validação.

    Attributes
    ----------
    validator:
        Nome do validador que detectou o erro.

    file:
        Arquivo onde o erro foi encontrado.

    field:
        Campo que apresentou erro.

    message:
        Descrição do erro.

    value:
        Valor inválido encontrado.
    """

    validator: str
    file: str
    field: str
    message: str
    value: object | None = None

    def to_dict(self) -> dict[str, object]:
        """
        Converte o erro para um dicionário.

        Returns
        -------
        dict
            Representação serializável do erro.
        """
        return {
            "validator": self.validator,
            "file": self.file,
            "field": self.field,
            "message": self.message,
            "value": self.value,
        }

    def __str__(self) -> str:
        """
        Retorna uma representação legível do erro.
        """
        location = f"{self.file}:{self.field}"

        if self.value is None:
            return (
                f"[{self.validator}] "
                f"{location} -> {self.message}"
            )

        return (
            f"[{self.validator}] "
            f"{location} -> {self.message} "
            f"(value={self.value!r})"
        )

