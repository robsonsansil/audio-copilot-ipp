"""
Audio Copilot

Official Driver
Allen & Heath

Allen & Heath Protocol.
"""

from __future__ import annotations

from .packet_builder import (
    PacketBuilder,
)
from .packet_parser import (
    PacketParser,
)


class AllenHeathProtocol:
    """
    Implementa o protocolo da Allen & Heath.
    """

    def __init__(
        self,
        packet_builder: PacketBuilder,
        packet_parser: PacketParser,
    ) -> None:
        """
        Inicializa o protocolo.

        Parameters
        ----------
        packet_builder
            Responsável por construir pacotes.

        packet_parser
            Responsável por interpretar pacotes.
        """
        self._packet_builder = packet_builder
        self._packet_parser = packet_parser

    @property
    def packet_builder(
        self,
    ) -> PacketBuilder:
        """
        Retorna o construtor de pacotes.
        """
        return self._packet_builder

    @property
    def packet_parser(
        self,
    ) -> PacketParser:
        """
        Retorna o interpretador de pacotes.
        """
        return self._packet_parser

    def build_packet(
        self,
    ) -> bytes:
        """
        Constrói um pacote.

        Returns
        -------
        bytes
            Pacote gerado.
        """
        return self.packet_builder.build()

    def parse_packet(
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
            Dados interpretados.
        """
        return self.packet_parser.parse(
            packet,
        )

    def __repr__(
        self,
    ) -> str:
        return (
            f"{self.__class__.__name__}()"
        )


__all__ = [
    "AllenHeathProtocol",
]
