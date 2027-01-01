"""
Audio Copilot

Official Driver Plugin
Midas

Heritage-D console.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class HeritageD:
    """
    Representa uma console Midas Heritage-D.

    Nesta implementação inicial a classe mantém apenas as
    informações básicas de identificação da console.
    Futuramente será integrada ao Console Driver Framework
    para oferecer suporte completo às funcionalidades da
    linha Heritage-D, incluindo descoberta, gerenciamento
    de conexão, sincronização de parâmetros,
    monitoramento em tempo real e execução de comandos.
    """

    console: ConsoleInfo

    def product_name(self) -> str:
        """
        Retorna o nome comercial da console.
        """

        return "Heritage-D"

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

        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"online={self.console.online})"
        )
