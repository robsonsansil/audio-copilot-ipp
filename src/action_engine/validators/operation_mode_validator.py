"""
Audio Copilot
Action Engine - OperationModeValidator

M2.7 — Validators

Implementa o Validator responsável por verificar se um
ActionPlan pode ser executado no modo operacional atual.

Este Validator valida exclusivamente a compatibilidade entre
o modo operacional do plano e os modos permitidos.

Ele não altera o ActionPlan, não modifica o modo operacional,
não executa Actions e não toma decisões finais sobre
aprovação.

A decisão final pertence ao Safety Engine.
"""

from __future__ import annotations

from collections.abc import Iterable

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class OperationModeValidator(Validator):
    """
    Validator responsável pela verificação do modo operacional.

    Este Validator verifica se o ActionPlan pode ser executado
    no modo operacional atual.

    Exemplos de utilização:

        • LIVE;
        • REHEARSAL;
        • RECORDING;
        • MAINTENANCE;
        • TEST.

    Fluxo arquitetural:

        ActionPlan
             ↓
    OperationModeValidator
             ↓
      ValidationResult
             ↓
        Safety Engine

    Este Validator nunca altera o ActionPlan recebido.
    """

    def __init__(
        self,
        allowed_modes: Iterable[str] | None = None,
    ) -> None:
        """
        Inicializa o OperationModeValidator.

        Parameters
        ----------
        allowed_modes:
            Coleção contendo os modos operacionais
            permitidos.
        """
        self._allowed_modes = set(allowed_modes or [])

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
        Valida o modo operacional do ActionPlan.

        Espera que o plano possua um atributo chamado
        ``operation_mode``.

        Quando nenhum modo permitido estiver configurado,
        todos os planos serão considerados válidos.
        """
        if not self._allowed_modes:
            return ValidationResult(
                success=True,
                validator=self.__class__.__name__,
                message="Operation mode validation succeeded.",
                code="OPERATION_MODE_OK",
                severity="INFO",
            )

        operation_mode = getattr(plan, "operation_mode", None)

        if operation_mode in self._allowed_modes:
            return ValidationResult(
                success=True,
                validator=self.__class__.__name__,
                message="Operation mode validation succeeded.",
                code="OPERATION_MODE_OK",
                severity="INFO",
            )

        return ValidationResult(
            success=False,
            validator=self.__class__.__name__,
            message=(
                f"Operation mode '{operation_mode}' is not allowed."
            ),
            code="INVALID_OPERATION_MODE",
            severity="ERROR",
        )

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do
        OperationModeValidator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(allowed_modes={len(self._allowed_modes)})"
        )

