"""
Audio Copilot

M2.5 — AuditEntry

Define a estrutura base de um registro de auditoria utilizado pelo
Audit Engine.

Um AuditEntry representa um único evento ocorrido durante a execução
de uma Action, preservando todas as informações necessárias para
rastreabilidade e diagnóstico.

Esta classe contém apenas os dados da auditoria e não implementa
qualquer regra de negócio.

Autor: Audio Copilot
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import uuid4


@dataclass(slots=True)
class AuditEntry:
    """
    Representa um registro de auditoria do Action Engine.

    Cada AuditEntry armazena todas as informações relevantes sobre
    uma execução realizada pelo Action Engine.

    Attributes
    ----------
    id:
        Identificador único do registro.

    action:
        Nome ou tipo da Action executada.

    operator:
        Identificação do operador responsável pela execução.

    source:
        Origem da solicitação.

    reason:
        Motivo da execução.

    old_parameters:
        Estado anterior dos parâmetros.

    new_parameters:
        Estado após a execução.

    result:
        Resultado produzido pela operação.

    duration:
        Tempo de execução em segundos.

    created_at:
        Data e hora da criação do registro.
    """

    action: str
    operator: str
    source: str
    reason: str
    old_parameters: dict[str, Any]
    new_parameters: dict[str, Any]
    result: Any
    duration: float

    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=datetime.now)

    def __repr__(self) -> str:
        """
        Representação textual do registro de auditoria.
        """
        return (
            f"{self.__class__.__name__}"
            f"(id='{self.id}', action='{self.action}')"
        )

