"""
Audio Copilot

Official Driver Plugin
Behringer

X32 base model.
"""

from dataclasses import dataclass

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class BehringerX32Base:
    """
    Classe base para todas as consoles da família Behringer
    X32.

    Esta classe reúne as informações comuns compartilhadas
    pelos modelos da linha X32 e servirá como base para os
    drivers específicos de cada console.
    """

    console: ConsoleInfo

    manufacturer: str = "Behringer"

    family: str = "X32"

    def supports_model(
        self,
        model: str,
    ) -> bool:
        """
        Verifica se o modelo informado corresponde à console.
        """

        return self.console.model == model

    @property
    def model(self) -> str:
        """
        Retorna o modelo da console.
        """

        return self.console.model

    @property
    def ip_address(self) -> str:
        """
        Retorna o endereço IP da console.
        """

        return self.console.ip_address

    @property
    def firmware(self) -> str:
        """
        Retorna a versão do firmware da console.
        """

        return self.console.firmware

    @property
    def online(self) -> bool:
        """
        Indica se a console está online.
        """

        return self.console.online

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"ip='{self.ip_address}', "
            f"online={self.online})"
        )
