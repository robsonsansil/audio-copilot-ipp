"""
Audio Copilot

Official Driver Plugin
Midas

M32 base class.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class M32Base:
    """
    Classe base para consoles da família Midas M32.

    Nesta implementação inicial a classe mantém apenas as
    informações básicas de identificação da console.
    Futuramente será integrada ao Console Driver Framework
    para fornecer funcionalidades comuns a todos os modelos
    da família M32, incluindo descoberta, gerenciamento de
    conexão, recursos suportados, monitoramento e execução
    de comandos.
    """

    console: ConsoleInfo

    def model(self) -> str:
        """
        Retorna o modelo da console.
        """

        return self.console.model

    def family(self) -> str:
        """
        Retorna a família da console.
        """

        return self.console.family

    def manufacturer(self) -> str:
        """
        Retorna o fabricante da console.
        """

        return self.console.manufacturer

    def firmware(self) -> str:
        """
        Retorna a versão de firmware.
        """

        return self.console.firmware

    def serial_number(self) -> str:
        """
        Retorna o número de série.
        """

        return self.console.serial_number

    def endpoint(self) -> str:
        """
        Retorna o endereço IP da console.
        """

        return self.console.endpoint()

    def is_online(self) -> bool:
        """
        Indica se a console está online.
        """

        return self.console.is_online()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"online={self.console.online})"
        )
