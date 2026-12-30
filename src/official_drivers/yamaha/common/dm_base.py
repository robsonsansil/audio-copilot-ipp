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
    Classe base para todas as consoles da famÃ­lia Yamaha DM.

    Esta implementaÃ§Ã£o inicial fornece apenas informaÃ§Ãµes
    institucionais da famÃ­lia.

    Futuramente esta classe serÃ¡ responsÃ¡vel por compartilhar
    funcionalidades comuns entre os modelos DM3 e DM7, como:

    - gerenciamento de canais;
    - controle de ganho;
    - roteamento;
    - cenas;
    - automaÃ§Ã£o;
    - comunicaÃ§Ã£o com a console.
    """

    manufacturer: str = MANUFACTURER
    family: str = "DM Series"

    def family_name(self) -> str:
        """
        Retorna o nome da famÃ­lia.
        """

        return self.family

    def supports_dante(self) -> bool:
        """
        Indica suporte Ã  tecnologia Dante.

        Nesta implementaÃ§Ã£o inicial retorna False.
        """

        return False

    def supports_remote_control(self) -> bool:
        """
        Indica suporte ao controle remoto.

        Nesta implementaÃ§Ã£o inicial retorna False.
        """

        return False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}')"
        )


