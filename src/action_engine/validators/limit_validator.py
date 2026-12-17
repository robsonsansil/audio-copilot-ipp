"""
Audio Copilot IPP

M2.7 — Limit Validator

Responsável por validar se os parâmetros de uma Action
estão dentro dos limites permitidos.

Este Validator não realiza qualquer alteração na Action.
Sua única responsabilidade é verificar limites previamente
informados.

Autor: Audio Copilot
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .validation_result import ValidationResult
from .validator import Validator


class LimitValidator(Validator):
    """
    Validator responsável por validar limites dos parâmetros.

    Nenhum cálculo é realizado.

    Apenas verifica se os valores pertencem aos limites
    previamente definidos.
    """

    def __init__(
        self,
        limits: Mapping[str, tuple[float | int, float | int]] | None = None,
    ) -> None:
        """
        Inicializa o Validator.

        Parameters
        ----------
        limits:
            Dicionário contendo os limites permitidos.

            Exemplo:

            {
                "gain": (-60.0, 20.0),
                "pan": (-100.0, 100.0),
            }
        """
        self._limits = dict(limits or {})

    def supports(self, action: Any) -> bool:
        """
        Este Validator suporta qualquer Action.
        """
        return True

    def validate(self, action: Any) -> ValidationResult:
        """
        Valida todos os parâmetros da Action.

        Espera que a Action possua um atributo
        chamado 'parameters', contendo um dicionário.

        Caso um parâmetro possua limite definido,
        seu valor deverá estar dentro do intervalo.
        """
        parameters = getattr(action, "parameters", {})

        for name, value in parameters.items():
            if name not in self._limits:
                continue

            minimum, maximum = self._limits[name]

            if value < minimum or value > maximum:
                return ValidationResult(
                    success=False,
                    message=(
                        f"Parameter '{name}' "
                        f"out of allowed range "
                        f"({minimum}..{maximum})."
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
            f"(limits={len(self._limits)})"
        )