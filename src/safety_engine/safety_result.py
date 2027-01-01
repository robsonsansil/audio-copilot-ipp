"""
safety_result.py

Resultado produzido pelo Safety Engine após validar uma ação.

O SafetyResult representa a decisão final do mecanismo de segurança,
informando se uma determinada ação foi aprovada ou bloqueada, bem como
a justificativa correspondente.

Esta estrutura é simples, auditável e independente de fabricantes de
consoles.
"""

from __future__ import annotations

from dataclasses import dataclass

from .safety_rule import SafetyRule


@dataclass(slots=True)
class SafetyResult:
    """
    Resultado de uma validação realizada pelo Safety Engine.
    """

    allowed: bool
    rule: SafetyRule
    message: str

    def __post_init__(self) -> None:
        """
        Valida os dados básicos do resultado.
        """
        self.message = self.message.strip()

        if not self.message:
            raise ValueError("Message cannot be empty.")

    @property
    def blocked(self) -> bool:
        """
        Indica se a ação foi bloqueada.
        """
        return not self.allowed

    @property
    def approved(self) -> bool:
        """
        Indica se a ação foi aprovada.
        """
        return self.allowed

    def __str__(self) -> str:
        """
        Retorna uma representação amigável do resultado.
        """
        status = "APPROVED" if self.allowed else "BLOCKED"

        return (
            f"{status} "
            f"(rule={self.rule.name}, "
            f"message={self.message})"
        )

