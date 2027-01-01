"""
Audio Copilot

Official Driver Plugin
Soundcraft

Capability Info.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class CapabilityInfo:
    """
    Representa as informações de uma capacidade
    suportada por uma console Soundcraft.

    Nesta primeira implementação a classe apenas
    armazena informações descritivas da
    capacidade.
    """

    name: str

    description: str = ""

    category: str = "general"

    supported: bool = True

    aliases: tuple[str, ...] = field(default_factory=tuple)

    @property
    def enabled(self) -> bool:
        """
        Indica se a capacidade está habilitada.
        """
        return self.supported

    @property
    def has_aliases(self) -> bool:
        """
        Indica se existem aliases cadastrados.
        """
        return bool(self.aliases)

    def enable(self) -> None:
        """
        Habilita a capacidade.
        """
        self.supported = True

    def disable(self) -> None:
        """
        Desabilita a capacidade.
        """
        self.supported = False

    def reset(self) -> None:
        """
        Reinicia o estado da capacidade.
        """
        self.supported = True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"category='{self.category}', "
            f"supported={self.supported})"
        )
