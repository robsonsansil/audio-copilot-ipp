"""
Audio Copilot

Official Driver Plugin
Soundcraft

Capability Detector.
"""

from .capability import Capability
from .capability_registry import CapabilityRegistry


class CapabilityDetector:
    """
    Responsável por detectar as capacidades
    disponíveis em uma console Soundcraft.

    Nesta primeira implementação nenhuma
    comunicação com a console é realizada.
    As capacidades são registradas
    manualmente.
    """

    def __init__(self) -> None:
        self._registry = CapabilityRegistry()

    @property
    def registry(self) -> CapabilityRegistry:
        """
        Retorna o registro de capacidades.
        """
        return self._registry

    def detect(self) -> tuple[Capability, ...]:
        """
        Retorna todas as capacidades registradas.

        Returns
        -------
        tuple[Capability, ...]
            Capacidades atualmente conhecidas.
        """
        return self._registry.all()

    def register(self, capability: Capability) -> None:
        """
        Registra uma capacidade.
        """
        self._registry.register(capability)

    def unregister(self, name: str) -> None:
        """
        Remove uma capacidade registrada.
        """
        self._registry.unregister(name)

    def clear(self) -> None:
        """
        Remove todas as capacidades registradas.
        """
        self._registry.clear()

    def count(self) -> int:
        """
        Retorna a quantidade de capacidades
        registradas.
        """
        return self._registry.count()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(capabilities={self.count()})"
        )
