"""
Audio Copilot IPP

Modelo de Equipamento.
"""

from dataclasses import dataclass

from database.models.base_model import BaseModel


@dataclass
class Equipment(BaseModel):
    """
    Representa um equipamento cadastrado no sistema.
    """

    id: int | None = None

    category: str = ""

    manufacturer: str = ""

    model: str = ""

    serial_number: str = ""

    asset_number: str = ""

    location: str = ""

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
            self.manufacturer,
            self.model,
            self.location,
            "Sim" if self.active else "Não",
        ]