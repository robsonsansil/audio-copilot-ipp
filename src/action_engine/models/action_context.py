"""
Audio Copilot IPP
Action Engine - ActionContext

M2.1 — Models

Representa o contexto de execução de uma Action.

Este modelo contém apenas informações descritivas que acompanham uma
ação durante todo o seu ciclo de vida.

Nenhuma lógica de negócio deverá ser implementada neste módulo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ActionContext:
    """
    Contexto de execução de uma ação.

    Attributes
    ----------
    operator:
        Nome ou identificação do operador responsável.

    source:
        Origem da ação.
        Exemplos:
            - manual
            - ai_supervisor
            - recommendation_engine
            - automation

    reason:
        Motivo da execução da ação.

    timestamp:
        Data e hora de criação do contexto.

    console:
        Identificação da console de áudio.

    snapshot:
        Snapshot associado antes da execução.

    notes:
        Observações adicionais.
    """

    operator: str = ""
    source: str = ""
    reason: str = ""
    timestamp: datetime = field(default_factory=datetime.now)
    console: str = ""
    snapshot: str = ""
    notes: str = ""

    def __repr__(self) -> str:
        return (
            "ActionContext("
            f"operator={self.operator!r}, "
            f"source={self.source!r}, "
            f"reason={self.reason!r}, "
            f"console={self.console!r}, "
            f"snapshot={self.snapshot!r})"
        )