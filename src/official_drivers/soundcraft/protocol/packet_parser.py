"""
Audio Copilot

Official Driver
Soundcraft

Packet Parser.
"""

from __future__ import annotations


class PacketParser:
    """
    Responsável por interpretar pacotes do
    protocolo Soundcraft.
    """

    def parse(
        self,
        packet: bytes,
    ) -> dict[str, bytes]:
        """
        Interpreta um pacote.

        Parameters
        ----------
        packet
            Pacote recebido.

        Returns
        -------
        dict[str, bytes]
            Informações extraídas do pacote.
        """
        return {
            "packet": packet,
        }

    def __call__(
        self,
        packet: bytes,
    ) -> dict[str, bytes]:
        """
        Permite utilizar a instância como função.
        """
        return self.parse(packet)

    def __repr__(
        self,
    ) -> str:
        return (
            f"{self.__class__.__name__}()"
        )


__all__ = [
    "PacketParser",
]
