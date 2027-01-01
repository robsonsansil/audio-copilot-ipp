"""
Audio Copilot

Official Driver Plugin
Midas

OSC packet builder.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasPacketBuilder:
    """
    Responsável pela construção de pacotes OSC utilizados
    pelo Driver Oficial Midas.

    Nesta implementação inicial o construtor gera apenas
    representações simplificadas das mensagens. Futuramente
    será responsável pela serialização completa conforme a
    especificação OSC utilizada pelas consoles Midas.
    """

    encoding: str = "utf-8"

    def build(
        self,
        address: str,
        *arguments: object,
    ) -> bytes:
        """
        Constrói um pacote OSC simplificado.
        """

        payload = " ".join(str(arg) for arg in arguments)

        if payload:
            message = f"{address} {payload}"
        else:
            message = address

        return message.encode(self.encoding)

    def build_bundle(
        self,
        *packets: bytes,
    ) -> bytes:
        """
        Constrói um bundle simplificado contendo vários
        pacotes.
        """

        return b"\n".join(packets)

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

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"encoding='{self.encoding}')"
        )
