"""
Audio Copilot

Official Driver Plugin
Midas

Capability registry.
"""

from dataclasses import dataclass, field

from src.official_drivers.midas.capabilities.capability import (
    MidasCapability,
)


@dataclass(slots=True)
class MidasCapabilityRegistry:
    """
    Responsável pelo registro das capacidades suportadas pelo
    Driver Oficial Midas.

    Nesta implementação inicial o registro mantém apenas uma
    coleção em memória das capacidades disponíveis.
    Futuramente será integrado ao Console Driver Framework
    para descoberta dinâmica, habilitação automática e
    gerenciamento de recursos conforme o modelo da console e
    a versão do firmware.
    """

    capabilities: dict[str, MidasCapability] = field(
        default_factory=dict,
    )

    def register(
        self,
        capability: MidasCapability,
    ) -> None:
        """
        Registra uma nova capacidade.
        """

        self.capabilities[capability.name] = capability

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove uma capacidade registrada.
        """

        self.capabilities.pop(name, None)

    def get(
        self,
        name: str,
    ) -> MidasCapability | None:
        """
        Retorna uma capacidade registrada.
        """

        return self.capabilities.get(name)

    def contains(
        self,
        name: str,
    ) -> bool:
        """
        Indica se uma capacidade está registrada.
        """

        return name in self.capabilities

    def clear(self) -> None:
        """
        Remove todas as capacidades registradas.
        """

        self.capabilities.clear()

    @property
    def capability_count(self) -> int:
        """
        Retorna a quantidade de capacidades registradas.
        """

        return len(self.capabilities)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"capabilities={self.capability_count})"
        )
