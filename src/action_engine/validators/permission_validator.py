"""
Audio Copilot
Action Engine - PermissionValidator

M2.7 — Validators

Implementa o Validator responsável por verificar as permissões
necessárias para execução de um ActionPlan.

Este Validator valida exclusivamente se o plano possui autorização
para ser executado.

Ele não autentica usuários, não altera o ActionPlan, não executa
Actions e não toma decisões finais sobre aprovação.

A decisão final pertence ao Safety Engine.
"""

from __future__ import annotations

from collections.abc import Iterable

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class PermissionValidator(Validator):
    """
    Validator responsável pela verificação de permissões.

    Este Validator verifica se o ActionPlan possui uma permissão
    autorizada para execução.

    Exemplos de utilização:

        • operador autorizado;
        • perfil permitido;
        • ambiente permitido;
        • modo administrador.

    Fluxo arquitetural:

        ActionPlan
             ↓
     PermissionValidator
             ↓
     ValidationResult
             ↓
       Safety Engine

    A autenticação dos usuários não faz parte deste Validator.
    """

    def __init__(
        self,
        allowed_permissions: Iterable[str] | None = None,
    ) -> None:
        """
        Inicializa o PermissionValidator.

        Parameters
        ----------
        allowed_permissions:
            Coleção contendo as permissões aceitas.
        """
        self._allowed_permissions = set(allowed_permissions or [])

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
        Valida a permissão do ActionPlan.

        Espera que o plano possua um atributo chamado
        ``permission``.

        Quando nenhuma permissão estiver configurada,
        todos os planos serão considerados válidos.
        """
        if not self._allowed_permissions:
            return ValidationResult(
                success=True,
                validator=self.__class__.__name__,
                message="Permission validation succeeded.",
                code="PERMISSION_OK",
                severity="INFO",
            )

        permission = getattr(plan, "permission", None)

        if permission in self._allowed_permissions:
            return ValidationResult(
                success=True,
                validator=self.__class__.__name__,
                message="Permission validation succeeded.",
                code="PERMISSION_OK",
                severity="INFO",
            )

        return ValidationResult(
            success=False,
            validator=self.__class__.__name__,
            message=f"Permission '{permission}' is not allowed.",
            code="PERMISSION_DENIED",
            severity="ERROR",
        )

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do PermissionValidator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(allowed_permissions={len(self._allowed_permissions)})"
        )

