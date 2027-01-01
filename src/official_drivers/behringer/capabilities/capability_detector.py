"""
Audio Copilot

Official Driver Plugin
Behringer

Capability detector.
"""

from dataclasses import dataclass

from src.official_drivers.behringer.capabilities.capability import (
    BehringerCapability,
)
from src.official_drivers.behringer.capabilities.capability_registry import (
    BehringerCapabilityRegistry,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class BehringerCapabilityDetector:
    """
    Responsável por detectar as capacidades suportadas por uma
    console Behringer.

    Nesta implementação inicial, todas as capacidades já
    registradas são consideradas suportadas pela console.
    """

    registry: BehringerCapabilityRegistry

    def detect(
        self,
        console: ConsoleInfo,
    ) -> list[BehringerCapability]:
        """
        Detecta as capacidades disponíveis para a console.

        Parameters
        ----------
        console
            Console que será analisada.

        Returns
        -------
        list[BehringerCapability]
            Lista de capacidades detectadas.
        """

        # A variável é mantida para futuras implementações
        # onde a detecção dependerá do modelo/firmware.
        _ = console

        return self.registry.all()

    def supports(
        self,
        console: ConsoleInfo,
        capability_name: str,
    ) -> bool:
        """
        Verifica se uma determinada capacidade é suportada.

        Parameters
        ----------
        console
            Console a ser analisada.
        capability_name
            Nome da capacidade.

        Returns
        -------
        bool
            True quando a capacidade é suportada.
        """

        return any(
            capability.name == capability_name
            for capability in self.detect(console)
        )
