"""
Audio Copilot IPP
Action Engine - M2.6 Snapshot Manager

snapshot.py

Define o modelo oficial de Snapshot utilizado pelo Snapshot Manager.

O Snapshot representa exclusivamente um objeto de dados (DTO),
sem qualquer regra de negócio associada.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class Snapshot:
    """
    Representa um Snapshot oficial do Action Engine.

    Um Snapshot armazena o estado necessário para permitir
    futura restauração pelo Rollback Manager.

    Esta classe contém apenas dados e não implementa
    qualquer regra de negócio.
    """

    snapshot_id: str
    state: Any

    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def date(self) -> str:
        """
        Retorna a data do Snapshot.

        Returns
        -------
        str
            Data no formato YYYY-MM-DD.
        """
        return self.timestamp.strftime("%Y-%m-%d")

    @property
    def time(self) -> str:
        """
        Retorna o horário do Snapshot.

        Returns
        -------
        str
            Horário no formato HH:MM:SS.
        """
        return self.timestamp.strftime("%H:%M:%S")

    def __repr__(self) -> str:
        return (
            f"Snapshot("
            f"snapshot_id={self.snapshot_id!r}, "
            f"timestamp={self.timestamp.isoformat()})"
        )