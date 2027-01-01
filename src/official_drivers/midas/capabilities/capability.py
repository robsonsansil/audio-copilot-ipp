"""
Audio Copilot

Official Driver Plugin
Midas

Capability.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.capability_info import (
    CapabilityInfo,
)


@dataclass(slots=True)
class MidasCapability:
    """
    Representa uma capacidade disponibilizada pelo Driver
    Oficial Midas.

    Nesta implementação inicial a capacidade encapsula apenas
    suas informações descritivas. Futuramente será integrada
    ao Console Driver Framework para habilitação dinâmica,
    verificação de dependências, requisitos de firmware e
    disponibilidade conforme o modelo da console.
    """

    info: CapabilityInfo

    def is_available(self) -> bool:
        """
        Indica se a capacidade está disponível para uso.
        """

        return self.info.is_available()

    def is_experimental(self) -> bool:
        """
        Indica se a capacidade é experimental.
        """

        return self.info.is_experimental()

    def requires_active_connection(self) -> bool:
        """
        Indica se a capacidade exige uma conexão ativa.
        """

        return self.info.requires_active_connection()

    @property
    def name(self) -> str:
        """
        Retorna o nome da capacidade.
        """

        return self.info.name

    @property
    def category(self) -> str:
        """
        Retorna a categoria da capacidade.
        """

        return self.info.category

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.info.name}', "
            f"available={self.info.is_available()})"
        )
