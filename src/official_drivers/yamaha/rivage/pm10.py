"""
Audio Copilot

Official Driver Plugin
Yamaha

PM10 console.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.common.rivage_base import (
    RivageBase,
)


@dataclass(slots=True)
class PM10(RivageBase):
    """
    Representa a console Yamaha PM10.

    Nesta implementação inicial a classe fornece apenas
    informações institucionais do modelo.

    Futuramente será responsável por implementar todas as
    funcionalidades específicas da PM10, incluindo:

    - mapeamento de canais;
    - controle de ganho;
    - roteamento;
    - gerenciamento de cenas;
    - sincronização de parâmetros;
    - monitoramento em tempo real;
    - integração com o Console Driver Framework.
    """

    model: str = "PM10"

    def model_name(self) -> str:
        """
        Retorna o nome do modelo.
        """

        return self.model

    def supports_model(self) -> bool:
        """
        Indica que o modelo é suportado.
        """

        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}', "
            f"model='{self.model}')"
        )



