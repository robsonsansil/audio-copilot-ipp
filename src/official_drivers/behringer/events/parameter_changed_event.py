"""
Audio Copilot

Official Driver Plugin
Behringer

Parameter changed event.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True, frozen=True)
class BehringerParameterChangedEvent:
    """
    Evento emitido quando um parâmetro da console Behringer é
    alterado.

    Este evento será utilizado futuramente pelo Console Driver
    Framework para sincronizar o estado da console e notificar
    os demais componentes do sistema.
    """

    console: ConsoleInfo

    parameter: str

    old_value: Any

    new_value: Any

    timestamp: datetime = field(default_factory=datetime.now)

    def has_changed(self) -> bool:
        """
        Indica se o valor do parâmetro foi alterado.
        """

        return self.old_value != self.new_value

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"parameter='{self.parameter}', "
            f"old_value={self.old_value!r}, "
            f"new_value={self.new_value!r}, "
            f"timestamp={self.timestamp.isoformat()})"
        )
