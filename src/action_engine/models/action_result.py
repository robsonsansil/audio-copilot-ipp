"""
Audio Copilot IPP
Action Engine - ActionResult

M2.1 — Models

Representa o resultado produzido após a execução de uma Action.

Este modelo contém exclusivamente informações sobre o resultado da
execução. Nenhuma lógica de negócio deverá ser implementada neste módulo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ActionResult:
    """
    Resultado da execução de uma Action.

    Attributes
    ----------
    success:
        Indica se a ação foi executada com sucesso.

    message:
        Mensagem descritiva do resultado.

    duration:
        Tempo de execução em segundos.

    timestamp:
        Data e hora da conclusão da execução.

    rollback_executed:
        Indica se houve rollback.

    executor:
        Executor responsável pela ação.
    """

    success: bool = False
    message: str = ""
    duration: float = 0.0
    timestamp: datetime = field(default_factory=datetime.now)
    rollback_executed: bool = False
    executor: str = ""

    def __repr__(self) -> str:
        return (
            "ActionResult("
            f"success={self.success}, "
            f"message={self.message!r}, "
            f"duration={self.duration:.3f}, "
            f"rollback_executed={self.rollback_executed}, "
            f"executor={self.executor!r})"
        )