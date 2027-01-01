"""
Audio Copilot

Official Driver Plugin
Yamaha

DM Series base.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


@dataclass(slots=True)
class DMBase:
    """
    Classe base para todas as consoles da família Yamaha DM.

    Esta implementação inicial fornece apenas informações
    institucionais da família.

    Futuramente esta classe será responsável por compartilhar
    funcionalidades comuns entre os modelos DM3 e DM7, como:

    - gerenciamento de canais;
    - controle de ganho;
    - roteamento;
    - cenas;
    - automação;
    - comunicação com a console.
    """

    manufacturer: str = MANUFACTURER
    family: str = "DM Series"

    def family_name(self) -> str:
        """
        Retorna o nome da família.
        """

        return self.family

    def supports_dante(self) -> bool:
        """
        Indica suporte à tecnologia Dante.

        Nesta implementação inicial retorna False.
        """

        return False

    def supports_remote_control(self) -> bool:
        """
        Indica suporte ao controle remoto.

        Nesta implementação inicial retorna False.
        """

        return False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}')"
        )



