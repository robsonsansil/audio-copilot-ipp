"""
Audio Copilot

Official Driver Plugin
Behringer

Discovery broadcast.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class BehringerBroadcast:
    """
    Responsável pelo envio de pacotes de descoberta (broadcast)
    para localizar consoles Behringer na rede.
    """

    address: str = "255.255.255.255"

    port: int = 10023

    message: bytes = b"/xinfo"

    enabled: bool = True

    def build_packet(self) -> bytes:
        """
        Retorna o pacote de broadcast.
        """

        return self.message

    def enable(self) -> None:
        """
        Habilita o broadcast.
        """

        self.enabled = True

    def disable(self) -> None:
        """
        Desabilita o broadcast.
        """

        self.enabled = False

    def is_enabled(self) -> bool:
        """
        Informa se o broadcast está habilitado.
        """

        return self.enabled
