"""
Audio Copilot

Official Driver Plugin
Midas

Heritage 3000 console.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class Heritage3000:
    """
    Representa uma console Midas Heritage 3000.

    Nesta implementação inicial a classe mantém apenas as
    informações básicas de identificação da console.
    Futuramente será integrada ao Console Driver Framework
    para oferecer suporte completo às funcionalidades da
    Heritage 3000, incluindo descoberta, gerenciamento de
    conexão, monitoramento, sincronização de parâmetros e
    integração com os componentes da plataforma.
    """

    console: ConsoleInfo

    def product_name(self) -> str:
        """
        Retorna o nome comercial da console.
        """

        return "Heritage 3000"

    def manufacturer(self) -> str:
        """
        Retorna o fabricante da console.
        """

        return self.console.manufacturer

    def model(self) -> str:
        """
        Retorna o modelo da console.
        """

        return self.console.model

    def firmware(self) -> str:
        """
        Retorna a versão do firmware.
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

    def supports_automation(self) -> bool:
        """
        Indica suporte aos recursos de automação.
        """

        return False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"online={self.console.online})"
        )
