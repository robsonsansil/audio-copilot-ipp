"""
Audio Copilot

Official Driver
Allen & Heath

Broadcast.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Broadcast:
    """
    Representa um endereço de broadcast utilizado
    durante a descoberta de equipamentos
    Allen & Heath.
    """

    host: str = "255.255.255.255"

    port: int = 51325

    @property
    def address(self) -> tuple[str, int]:
        """
        Retorna o endereço de broadcast.
        """

        return (
            self.host,
            self.port,
        )


__all__ = [
    "Broadcast",
]
