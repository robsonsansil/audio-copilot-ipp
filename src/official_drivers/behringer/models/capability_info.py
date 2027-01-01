"""
Audio Copilot

Official Driver Plugin
Behringer

Capability information model.
"""

from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class CapabilityInfo:
    """
    Representa uma capacidade suportada por uma console
    Behringer.

    Esta classe descreve uma funcionalidade disponibilizada
    pelo Driver Oficial, incluindo informações de suporte,
    disponibilidade e metadados que poderão ser utilizados
    futuramente pelo Console Driver Framework.
    """

    name: str

    description: str = ""

    category: str = "General"

    supported: bool = True

    enabled: bool = True

    experimental: bool = False

    requires_connection: bool = False

    minimum_firmware: str = ""

    tags: tuple[str, ...] = field(default_factory=tuple)

    def is_available(self) -> bool:
        """
        Indica se a capacidade está disponível para uso.
        """

        return self.supported and self.enabled

    def is_experimental(self) -> bool:
        """
        Indica se a capacidade é experimental.
        """

        return self.experimental

    def requires_active_connection(self) -> bool:
        """
        Indica se a capacidade exige uma conexão ativa com a
        console.
        """

        return self.requires_connection

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"category='{self.category}', "
            f"supported={self.supported}, "
            f"enabled={self.enabled})"
        )
