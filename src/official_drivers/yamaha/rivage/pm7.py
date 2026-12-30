"""
Audio Copilot

Official Driver Plugin
Yamaha

PM7 console.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.common.rivage_base import (
    RivageBase,
)


@dataclass(slots=True)
class PM7(RivageBase):
    """
    Representa a console Yamaha PM7.

    Nesta implementaÃ§Ã£o inicial a classe fornece apenas
    informaÃ§Ãµes institucionais do modelo.

    Futuramente serÃ¡ responsÃ¡vel por implementar todas as
    funcionalidades especÃ­ficas da PM7, incluindo:

    - mapeamento de canais;
    - controle de ganho;
    - roteamento;
    - gerenciamento de cenas;
    - sincronizaÃ§Ã£o de parÃ¢metros;
    - monitoramento em tempo real;
    - integraÃ§Ã£o com o Console Driver Framework.
    """

    model: str = "PM7"

    def model_name(self) -> str:
        """
        Retorna o nome do modelo.
        """

        return self.model

    def supports_model(self) -> bool:
        """
        Indica que o modelo Ã© suportado.
        """

        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}', "
            f"model='{self.model}')"
        )


