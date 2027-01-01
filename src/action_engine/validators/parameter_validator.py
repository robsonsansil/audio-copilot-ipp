"""
Audio Copilot
Action Engine - ParameterValidator

M2.7 — Validators

Implementa o Validator responsável por verificar a consistência
dos parâmetros necessários para execução de um ActionPlan.

Este Validator valida exclusivamente os parâmetros obrigatórios
esperados pelo plano.

Ele não altera parâmetros, não corrige valores, não executa
Actions e não toma decisões finais sobre aprovação.

A decisão final pertence ao Safety Engine.
"""

from __future__ import annotations

from collections.abc import Mapping

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class ParameterValidator(Validator):
    """
    Validator responsável pela verificação dos parâmetros.

    Este Validator verifica se o ActionPlan possui todos os
    parâmetros obrigatórios e se seus respectivos tipos são
    compatíveis.

    Exemplos de utilização:

        • parâmetros obrigatórios;
        • tipos corretos;
        • parâmetros incompatíveis;
        • valores ausentes.

    Fluxo arquitetural:

        ActionPlan
             ↓
     ParameterValidator
             ↓
     ValidationResult
             ↓
       Safety Engine

    Este Validator nunca altera os parâmetros recebidos.
    """

    def __init__(
        self,
        required_parameters: Mapping[str, type] | None = None,
    ) -> None:
        """
        Inicializa o ParameterValidator.

        Parameters
        ----------
        required_parameters:
            Mapeamento contendo os parâmetros obrigatórios
            e seus respectivos tipos.
        """
        self._required_parameters = dict(required_parameters or {})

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
        Valida os parâmetros obrigatórios do ActionPlan.

        Espera que o plano possua um atributo chamado
        ``parameters`` contendo um dicionário.

        Quando nenhum parâmetro obrigatório estiver configurado,
        todos os planos serão considerados válidos.
        """
        if not self._required_parameters:
            return ValidationResult(
                success=True,
                validator=self.__class__.__name__,
                message="Parameter validation succeeded.",
                code="PARAMETERS_OK",
                severity="INFO",
            )

        parameters = getattr(plan, "parameters", None)

        if not isinstance(parameters, dict):
            return ValidationResult(
                success=False,
                validator=self.__class__.__name__,
                message="Parameters must be a dictionary.",
                code="INVALID_PARAMETERS",
                severity="ERROR",
            )

        for name, expected_type in self._required_parameters.items():

            if name not in parameters:
                return ValidationResult(
                    success=False,
                    validator=self.__class__.__name__,
                    message=f"Missing required parameter '{name}'.",
                    code="MISSING_PARAMETER",
                    severity="ERROR",
                )

            value = parameters[name]

            if not isinstance(value, expected_type):
                return ValidationResult(
                    success=False,
                    validator=self.__class__.__name__,
                    message=(
                        f"Parameter '{name}' must be of type "
                        f"{expected_type.__name__}."
                    ),
                    code="INVALID_PARAMETER_TYPE",
                    severity="ERROR",
                )

        return ValidationResult(
            success=True,
            validator=self.__class__.__name__,
            message="Parameter validation succeeded.",
            code="PARAMETERS_OK",
            severity="INFO",
        )

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ParameterValidator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(required_parameters="
            f"{len(self._required_parameters)})"
        )

