"""
Audio Copilot IPP

Modelo de Preset.
"""

from dataclasses import dataclass

from database.models.base_model import BaseModel


@dataclass
class Preset(BaseModel):
    """
    Representa um Preset da biblioteca do sistema.
    """

    id: int | None = None

    category: str = ""

    preset_type: str = ""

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
            self.preset_type,
            "Sim" if self.active else "Não",
        ]