"""
Audio Copilot
Action Engine - LimitValidator

M2.7 — Validators

Implementa o Validator responsável por verificar se os parâmetros
de um ActionPlan permanecem dentro dos limites permitidos.

Este Validator valida exclusivamente os limites previamente
configurados para cada parâmetro.

Ele não altera parâmetros, não executa Actions e não toma decisões
sobre aprovação do plano.

A decisão final pertence ao Safety Engine.
"""

from __future__ import annotations

from collections.abc import Mapping

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class LimitValidator(Validator):
    """
    Validator responsável pela verificação de limites.

    Este Validator verifica se os parâmetros presentes no
    ActionPlan permanecem dentro dos limites permitidos.

    Exemplos de utilização:

        • ganho máximo;
        • ganho mínimo;
        • PAN permitido;
        • frequência máxima;
        • frequência mínima.

    Fluxo arquitetural:

        ActionPlan
             ↓
        LimitValidator
             ↓
      ValidationResult
             ↓
        Safety Engine

    Este Validator nunca altera os parâmetros recebidos.
    """

    def __init__(
        self,
        limits: Mapping[
            str,
            tuple[float | int, float | int],
        ]
        | None = None,
    ) -> None:
        """
        Inicializa o LimitValidator.

        Parameters
        ----------
        limits:
            Dicionário contendo os limites permitidos para cada
            parâmetro.

            Exemplo::

                {
                    "gain": (-60.0, 20.0),
                    "pan": (-100.0, 100.0),
                }
        """
        self._limits = dict(limits or {})

    def supports(self, plan: ActionPlan) -> bool:
        """
        Este Validator suporta qualquer ActionPlan.
        """
        return True

    def validate(
        self,
        plan: ActionPlan,
    ) -> ValidationResult:
        """
        Valida os limites dos parâmetros do ActionPlan.

        Espera que o plano possua um atributo chamado
        ``parameters`` contendo um dicionário.

        Apenas os parâmetros configurados em ``limits`` serão
        avaliados.
        """
        parameters = getattr(plan, "parameters", {})

        if not isinstance(parameters, dict):
            return ValidationResult(
                success=False,
                validator=self.__class__.__name__,
                message="Parameters must be a dictionary.",
                code="INVALID_PARAMETERS",
                severity="ERROR",
            )

        for name, value in parameters.items():

            if name not in self._limits:
                continue

            minimum, maximum = self._limits[name]

            if value < minimum or value > maximum:
                return ValidationResult(
                    success=False,
                    validator=self.__class__.__name__,
                    message=(
                        f"Parameter '{name}' "
                        f"out of allowed range "
                        f"({minimum}..{maximum})."
                    ),
                    code="LIMIT_EXCEEDED",
                    severity="ERROR",
                )

        return ValidationResult(
            success=True,
            validator=self.__class__.__name__,
            message="Limit validation succeeded.",
            code="LIMITS_OK",
            severity="INFO",
        )

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do LimitValidator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(limits={len(self._limits)})"
        )

