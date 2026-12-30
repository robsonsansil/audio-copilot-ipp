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
    Classe base para todas as consoles da famÃ­lia Yamaha
    Rivage PM Series.

    Esta implementaÃ§Ã£o inicial fornece apenas informaÃ§Ãµes
    institucionais da famÃ­lia.

    Futuramente esta classe serÃ¡ responsÃ¡vel por compartilhar
    funcionalidades comuns entre os modelos PM3, PM5, PM7 e
    PM10, incluindo:

    - gerenciamento de canais;
    - controle de ganho;
    - roteamento;
    - gerenciamento de cenas;
    - automaÃ§Ã£o;
    - sincronizaÃ§Ã£o de parÃ¢metros;
    - comunicaÃ§Ã£o com a console;
    - integraÃ§Ã£o com o Console Driver Framework.
    """

    manufacturer: str = MANUFACTURER
    family: str = "Rivage PM Series"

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


