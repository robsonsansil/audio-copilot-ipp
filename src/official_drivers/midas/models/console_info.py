"""
Audio Copilot

Official Driver Plugin
Midas

Console information model.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ConsoleInfo:
    """
    Representa as informações básicas de uma console Midas.

    Esta classe reúne os principais dados de identificação
    utilizados pelo Driver Oficial para descoberta,
    conexão e gerenciamento da console.
    """

    manufacturer: str = "Midas"

    family: str = ""

    model: str = ""

    serial_number: str = ""

    firmware: str = ""

    ip_address: str = ""

    mac_address: str = ""

    online: bool = False

    def endpoint(self) -> str:
        """
        Retorna o endereço utilizado para identificar
        a console na rede.
        """

        return self.ip_address

    def is_online(self) -> bool:
        """
        Indica se a console está online.
        """

        return self.online

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"ip='{self.ip_address}', "
            f"online={self.online})"
        )
