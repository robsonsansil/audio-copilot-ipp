"""
Audio Copilot

Official Driver Plugin
Midas

Parameter changed event.
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class MidasParameterChangedEvent:
    """
    Representa um evento emitido quando um parâmetro de uma
    console Midas é alterado.

    Nesta implementação inicial o evento contém apenas as
    informações básicas relacionadas à alteração de um
    parâmetro. Futuramente será integrado ao Console Driver
    Framework para propagação de eventos, auditoria,
    sincronização de estado e monitoramento em tempo real.
    """

    parameter: str

    old_value: object

    new_value: object

    channel: str = ""

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC),
    )

    def has_changed(self) -> bool:
        """
        Indica se o valor foi alterado.
        """

        return self.old_value != self.new_value

    def has_channel(self) -> bool:
        """
        Indica se a alteração está associada a um canal.
        """

        return bool(self.channel)

    def value_pair(self) -> tuple[object, object]:
        """
        Retorna os valores anterior e atual.
        """

        return (
            self.old_value,
            self.new_value,
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"parameter='{self.parameter}', "
            f"old_value={self.old_value!r}, "
            f"new_value={self.new_value!r})"
        )
