"""
Audio Copilot
Action Engine - ConflictValidator

M2.7 — Validators

Implementa o Validator responsável por verificar conflitos
existentes em um ActionPlan.

Este Validator valida exclusivamente a existência de conflitos
previamente identificados.

Ele não resolve conflitos, não altera o ActionPlan,
não executa Actions e não toma decisões finais sobre
aprovação.

A decisão final pertence ao Safety Engine.
"""

from __future__ import annotations

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class ConflictValidator(Validator):
    """
    Validator responsável pela verificação de conflitos.

    Este Validator verifica se o ActionPlan possui conflitos
    previamente identificados.

    Exemplos de utilização:

        • alterações incompatíveis;
        • alteração simultânea do mesmo parâmetro;
        • ações mutuamente exclusivas.

    Fluxo arquitetural:

        ActionPlan
             ↓
      ConflictValidator
             ↓
      ValidationResult
             ↓
        Safety Engine

    Este Validator nunca altera o ActionPlan recebido.
    """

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
        Valida se existe conflito para o ActionPlan.

        Espera que o plano possua um atributo chamado
        ``has_conflict``.

        Quando o atributo não existir, assume que não
        existem conflitos.
        """
        has_conflict = getattr(plan, "has_conflict", False)

        if has_conflict:
            return ValidationResult(
                success=False,
                validator=self.__class__.__name__,
                message="Conflict detected.",
                code="CONFLICT_DETECTED",
                severity="ERROR",
            )

        return ValidationResult(
            success=True,
            validator=self.__class__.__name__,
            message="Conflict validation succeeded.",
            code="NO_CONFLICT",
            severity="INFO",
        )

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do
        ConflictValidator.
        """
        return f"{self.__class__.__name__}()"

