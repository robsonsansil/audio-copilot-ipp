"""
Audio Copilot

Official Driver
Allen & Heath

Packet Builder.
"""

from __future__ import annotations


class PacketBuilder:
    """
    Responsável por construir pacotes do
    protocolo Allen & Heath.
    """

    def build(self) -> bytes:
        """
        Constrói um pacote.

        Returns
        -------
        bytes
            Pacote gerado.
        """
        return b""

    def __call__(self) -> bytes:
        """
        Permite utilizar a instância como função.
        """
        return self.build()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}()"
        )


__all__ = [
    "PacketBuilder",
]
