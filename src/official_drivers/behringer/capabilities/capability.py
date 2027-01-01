"""
Audio Copilot

Official Driver Plugin
Behringer

Capability model.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BehringerCapability:
    """
    Representa uma capacidade (feature) suportada por uma
    console Behringer.

    Esta classe descreve uma funcionalidade disponível para o
    Driver Oficial e poderá ser utilizada futuramente pelo
    Capability Detector e pelo Console Driver Framework.
    """

    name: str

    description: str = ""

    supported: bool = True

    experimental: bool = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"supported={self.supported})"
        )
