"""
Audio Copilot

Official Driver Plugin
Midas

Capability detector.
"""

from dataclasses import dataclass

from src.official_drivers.midas.capabilities.capability_registry import (
    MidasCapabilityRegistry,
)
from src.official_drivers.midas.models.capability_info import (
    CapabilityInfo,
)


@dataclass(slots=True)
class MidasCapabilityDetector:
    """
    Responsável por detectar as capacidades disponíveis em
    uma console Midas.

    Nesta implementação inicial o detector realiza apenas a
    identificação lógica de capacidades previamente
    registradas. Futuramente será integrado ao Console
    Driver Framework para detectar automaticamente os
    recursos suportados conforme o modelo da console, versão
    de firmware e estado da conexão.
    """

    registry: MidasCapabilityRegistry

    def detect(
        self,
        capability: CapabilityInfo,
    ) -> bool:
        """
        Verifica se uma capacidade está registrada e
        disponível.
        """

        registered = self.registry.get(capability.name)

        if registered is None:
            return False

        return registered.is_available()

    def is_supported(
        self,
        capability_name: str,
    ) -> bool:
        """
        Indica se uma capacidade registrada está disponível.
        """

        capability = self.registry.get(capability_name)

        if capability is None:
            return False

        return capability.is_available()

    def available_count(self) -> int:
        """
        Retorna a quantidade de capacidades disponíveis.
        """

        return sum(
            capability.is_available()
            for capability in self.registry.capabilities.values()
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"registered={self.registry.capability_count})"
        )
