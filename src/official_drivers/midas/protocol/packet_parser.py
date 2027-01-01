"""
Audio Copilot

Official Driver Plugin
Midas

OSC packet parser.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasPacketParser:
    """
    Responsável pela interpretação de pacotes OSC
    utilizados pelo Driver Oficial Midas.

    Nesta implementação inicial o parser realiza apenas uma
    decodificação simplificada das mensagens. Futuramente
    será responsável pela desserialização completa conforme a
    especificação OSC utilizada pelas consoles Midas.
    """

    encoding: str = "utf-8"

    def parse(
        self,
        packet: bytes,
    ) -> tuple[str, tuple[str, ...]]:
        """
        Interpreta um pacote OSC simplificado.

        Retorna uma tupla contendo o endereço OSC e seus
        argumentos em formato textual.
        """

        message = packet.decode(self.encoding).strip()

        if not message:
            return "", ()

        parts = message.split()

        return (
            parts[0],
            tuple(parts[1:]),
        )

    def decode(
        self,
        packet: bytes,
    ) -> str:
        """
        Decodifica um pacote para representação textual.
        """

        return packet.decode(self.encoding)

    def packet_size(
        self,
        packet: bytes,
    ) -> int:
        """
        Retorna o tamanho do pacote em bytes.
        """

        return len(packet)

    def is_empty(
        self,
        packet: bytes,
    ) -> bool:
        """
        Indica se o pacote está vazio.
        """

        return len(packet) == 0

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"encoding='{self.encoding}')"
        )
