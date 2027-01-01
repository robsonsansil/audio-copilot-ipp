"""
Audio Copilot

Official Driver Plugin
Soundcraft

Capability.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Capability:
    """
    Representa uma capacidade suportada por uma
    console Soundcraft.

    Nesta primeira implementação a capacidade
    apenas armazena suas informações básicas.
    """

    name: str

    description: str = ""

    supported: bool = True

    category: str = "general"

    aliases: tuple[str, ...] = field(default_factory=tuple)

    @property
    def enabled(self) -> bool:
        """
        Indica se a capacidade está disponível.
        """
        return self.supported

    def supports(self, name: str) -> bool:
        """
        Verifica se um nome corresponde a esta
        capacidade.
        """
        normalized = name.strip().lower()

        if normalized == self.name.lower():
            return True

        return normalized in (
            alias.lower()
            for alias in self.aliases
        )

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

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"supported={self.supported})"
        )
