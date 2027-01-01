"""
Audio Copilot

Official Driver Plugin
Soundcraft

Parameter Changed Event.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class ParameterChangedEvent:
    """
    Representa um evento de alteração de parâmetro
    em uma console Soundcraft.

    Nesta primeira implementação o evento apenas
    armazena as informações básicas da alteração.
    """

    parameter: str

    old_value: Any

    new_value: Any

    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def changed(self) -> bool:
        """
        Indica se o valor foi alterado.
        """
        return self.old_value != self.new_value

    @property
    def identifier(self) -> str:
        """
        Retorna o identificador do parâmetro.
        """
        return self.parameter

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"parameter='{self.parameter}', "
            f"old_value={self.old_value!r}, "
            f"new_value={self.new_value!r})"
        )
