"""
Audio Copilot IPP
Action Engine - Audit

M2.5 — Audit Entry

Representa um único registro oficial de auditoria.

Esta classe é um modelo de dados imutável responsável por armazenar
as informações referentes à execução de uma Action.

Responsabilidades
-----------------
- armazenar operador;
- armazenar data;
- armazenar horário;
- armazenar origem;
- armazenar motivo;
- armazenar parâmetros antigos;
- armazenar parâmetros novos;
- armazenar resultado;
- armazenar duração da execução;
- preservar integralmente os dados recebidos.

Esta classe não implementa regras de negócio.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class AuditEntry:
    """
    Representa um registro oficial de auditoria.
    """

    operator: str
    source: str
    reason: str
    old_parameters: dict[str, Any]
    new_parameters: dict[str, Any]
    result: Any
    duration: float

    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def date(self) -> str:
        """Retorna a data da auditoria."""
        return self.timestamp.strftime("%Y-%m-%d")

    @property
    def time(self) -> str:
        """Retorna o horário da auditoria."""
        return self.timestamp.strftime("%H:%M:%S")

    def __repr__(self) -> str:
        return (
            "AuditEntry("
            f"operator={self.operator!r}, "
            f"source={self.source!r}, "
            f"reason={self.reason!r}, "
            f"result={self.result!r}, "
            f"duration={self.duration!r})"
        )