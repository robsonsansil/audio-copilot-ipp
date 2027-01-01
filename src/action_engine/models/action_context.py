"""
Audio Copilot
Action Engine - ActionContext

M2.1 — Models

Representa o contexto operacional de execução de uma Action.

Este modelo contém exclusivamente informações descritivas que acompanham
uma Action durante todo o seu ciclo de vida.

O ActionContext não possui qualquer lógica de negócio, validação,
comunicação com a console ou tomada de decisão.

Seu objetivo é fornecer contexto suficiente para auditoria,
rastreabilidade e futuras análises da plataforma.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True, slots=True)
class ActionContext:
    """
    Contexto operacional de uma Action.

    O contexto acompanha a Action desde sua criação pelo Decision
    Engine até sua execução pelo Action Engine.

    Fluxo típico:

        Evidence
            ↓
        Decision Engine
            ↓
        ActionPlan
            ↓
        Action
            ↓
        ActionContext
            ↓
        Safety Engine
            ↓
        Action Engine
            ↓
        Auditoria

    Attributes
    ----------
    operator:
        Identificação do operador responsável pela execução.

    source:
        Origem da Action.

        Exemplos:
            - manual
            - ai_supervisor
            - recommendation_engine
            - automation

    reason:
        Motivo que originou a Action.

    timestamp:
        Data e hora de criação do contexto.

    console:
        Identificação da console utilizada.

    driver:
        Driver responsável pela comunicação com a console.

    firmware:
        Versão do firmware da console.

    snapshot:
        Snapshot associado antes da execução.

    session_id:
        Identificador da sessão operacional.

    event_id:
        Identificador do evento ou apresentação.

    notes:
        Observações adicionais.
    """

    #: Operador responsável.
    operator: str = ""

    #: Origem da Action.
    source: str = ""

    #: Justificativa da execução.
    reason: str = ""

    #: Data e hora de criação.
    timestamp: datetime = field(default_factory=datetime.now)

    #: Console utilizada.
    console: str = ""

    #: Driver utilizado.
    driver: str = ""

    #: Firmware da console.
    firmware: str = ""

    #: Snapshot associado.
    snapshot: str = ""

    #: Sessão operacional.
    session_id: str = ""

    #: Evento relacionado.
    event_id: str = ""

    #: Observações adicionais.
    notes: str = ""

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ActionContext.
        """
        return (
            "ActionContext("
            f"operator={self.operator!r}, "
            f"source={self.source!r}, "
            f"console={self.console!r}, "
            f"driver={self.driver!r}, "
            f"session_id={self.session_id!r})"
        )

