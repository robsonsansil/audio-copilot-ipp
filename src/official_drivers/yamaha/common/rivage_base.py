"""
Audio Copilot

Official Driver Plugin
Yamaha

Rivage PM Series base.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


@dataclass(slots=True)
class RivageBase:
    """
    Classe base para todas as consoles da família Yamaha
    Rivage PM Series.

    Esta implementação inicial fornece apenas informações
    institucionais da família.

    Futuramente esta classe será responsável por compartilhar
    funcionalidades comuns entre os modelos PM3, PM5, PM7 e
    PM10, incluindo:

    - gerenciamento de canais;
    - controle de ganho;
    - roteamento;
    - gerenciamento de cenas;
    - automação;
    - sincronização de parâmetros;
    - comunicação com a console;
    - integração com o Console Driver Framework.
    """

    manufacturer: str = MANUFACTURER
    family: str = "Rivage PM Series"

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



