"""
Audio Copilot

Official Driver Plugin
Soundcraft

Capability Registry.
"""

from .capability import Capability


class CapabilityRegistry:
    """
    Registro de capacidades suportadas pelo
    Plugin Oficial da Soundcraft.

    Nesta primeira implementação as capacidades
    são armazenadas apenas em memória.
    """

    def __init__(self) -> None:
        self._capabilities: dict[str, Capability] = {}

    def register(self, capability: Capability) -> None:
        """
        Registra uma capacidade.
        """
        self._capabilities[capability.name] = capability

    def unregister(self, name: str) -> None:
        """
        Remove uma capacidade do registro.
        """
        self._capabilities.pop(name, None)

    def get(self, name: str) -> Capability | None:
        """
        Retorna uma capacidade pelo nome.
        """
        return self._capabilities.get(name)

    def exists(self, name: str) -> bool:
        """
        Verifica se uma capacidade está registrada.
        """
        return name in self._capabilities

    def clear(self) -> None:
        """
        Remove todas as capacidades registradas.
        """
        self._capabilities.clear()

    def count(self) -> int:
        """
        Retorna a quantidade de capacidades
        registradas.
        """
        return len(self._capabilities)

    def all(self) -> tuple[Capability, ...]:
        """
        Retorna todas as capacidades registradas.
        """
        return tuple(self._capabilities.values())

    def names(self) -> tuple[str, ...]:
        """
        Retorna os nomes das capacidades registradas.
        """
        return tuple(self._capabilities.keys())

    def __len__(self) -> int:
        return len(self._capabilities)

    def __contains__(self, name: str) -> bool:
        return name in self._capabilities

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(count={self.count()})"
        )
