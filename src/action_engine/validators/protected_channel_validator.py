"""
Audio Copilot
Action Engine - ProtectedChannelValidator

M2.7 — Validators

Implementa o Validator responsável por impedir alterações em canais
protegidos.

Este Validator valida exclusivamente se o ActionPlan tenta executar
ações sobre canais protegidos.

Ele não altera o ActionPlan, não modifica a configuração dos canais,
não executa Actions e não toma decisões finais sobre aprovação.

A decisão final pertence ao Safety Engine.
"""

from __future__ import annotations

from collections.abc import Iterable

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.validators.validation_result import ValidationResult
from src.action_engine.validators.validator import Validator


class ProtectedChannelValidator(Validator):
    """
    Validator responsável pela verificação de canais protegidos.

    Este Validator verifica se o ActionPlan tenta atuar sobre um canal
    protegido.

    Exemplos de utilização:

        • master;
        • retorno técnico;
        • canais bloqueados;
        • canais reservados.

    Fluxo arquitetural:

        ActionPlan
             ↓
    ProtectedChannelValidator
             ↓
     ValidationResult
             ↓
       Safety Engine

    A proteção dos canais é apenas verificada por este Validator.
    Nenhuma configuração é alterada.
    """

    def __init__(
        self,
        protected_channels: Iterable[int | str] | None = None,
    ) -> None:
        """
        Inicializa o ProtectedChannelValidator.

        Parameters
        ----------
        protected_channels:
            Coleção contendo os canais protegidos.
        """
        self._protected_channels = set(protected_channels or [])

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
        Valida se o canal do ActionPlan está protegido.

        Espera que o plano possua um atributo chamado ``channel``.

        Quando nenhum canal protegido estiver configurado, todos os
        planos serão considerados válidos.
        """
        if not self._protected_channels:
            return ValidationResult(
                success=True,
                validator=self.__class__.__name__,
                message="Channel validation succeeded.",
                code="CHANNEL_OK",
                severity="INFO",
            )

        channel = getattr(plan, "channel", None)

        if channel in self._protected_channels:
            return ValidationResult(
                success=False,
                validator=self.__class__.__name__,
                message=f"Channel '{channel}' is protected.",
                code="CHANNEL_PROTECTED",
                severity="ERROR",
            )

        return ValidationResult(
            success=True,
            validator=self.__class__.__name__,
            message="Channel validation succeeded.",
            code="CHANNEL_OK",
            severity="INFO",
        )

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do
        ProtectedChannelValidator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(protected_channels={len(self._protected_channels)})"
        )

