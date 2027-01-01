"""
Audio Copilot

Official Driver Plugin
Behringer

Capability registry.
"""

from dataclasses import dataclass, field

from src.official_drivers.behringer.capabilities.capability import (
    BehringerCapability,
)


@dataclass(slots=True)
class BehringerCapabilityRegistry:
    """
    Registro das capacidades suportadas pelo Driver Oficial
    Behringer.

    Nesta implementação inicial, as capacidades são mantidas
    apenas em memória.
    """

    capabilities: dict[str, BehringerCapability] = field(
        default_factory=dict
    )

    def register(
        self,
        capability: BehringerCapability,
    ) -> None:
        """
        Registra uma capacidade.
        """

        self.capabilities[capability.name] = capability

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove uma capacidade.
        """

        self.capabilities.pop(name, None)

    def get(
        self,
        name: str,
    ) -> BehringerCapability | None:
        """
        Retorna uma capacidade pelo nome.
        """

        return self.capabilities.get(name)

    def all(self) -> list[BehringerCapability]:
        """
        Retorna todas as capacidades registradas.
        """

        return list(self.capabilities.values())

    def clear(self) -> None:
        """
        Remove todas as capacidades registradas.
        """

        self.capabilities.clear()

    @property
    def count(self) -> int:
        """
        Quantidade de capacidades registradas.
        """

        return len(self.capabilities)
