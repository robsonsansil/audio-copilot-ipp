"""
Audio Copilot IPP

Modelo de Evento.
"""

from dataclasses import dataclass

from database.models.base_model import BaseModel


@dataclass
class Event(BaseModel):
    """
    Representa uma execução de um Projeto.

    Cada evento corresponde a uma ocorrência real,
    como um culto, ensaio, casamento ou conferência.
    """

    id: int | None = None

    project_id: int | None = None

    event_date: str = ""

    event_time: str = ""

    location: str = ""

    operator: str = ""

    status: str = "Planejado"

    notes: str = ""

    # ==================================================
    # Interface
    # ==================================================

    def to_row(self):
        """
        Retorna os dados utilizados pela tabela.
        """

        return [
            "★" if self.favorite else "",
            self.name,
            self.event_date,
            self.event_time,
            self.location,
            self.operator,
            self.status,
        ]