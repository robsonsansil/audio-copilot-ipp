"""
Audio Copilot IPP

Modelo de Projeto.
"""

from dataclasses import dataclass

from database.models.base_model import BaseModel


@dataclass
class Project(BaseModel):
    """
    Representa um Projeto do Audio Copilot IPP.

    Um projeto é um modelo permanente utilizado como
    base para criação de eventos.
    """

    id: int | None = None

    category: str = ""

    location: str = ""

    responsible: str = ""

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
            self.category,
            self.location,
            self.responsible,
            "Sim" if self.active else "Não",
        ]