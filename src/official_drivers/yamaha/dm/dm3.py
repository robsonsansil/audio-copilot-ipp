"""
Audio Copilot

Official Driver Plugin
Yamaha

DM3 console.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.common.dm_base import (
    DMBase,
)


@dataclass(slots=True)
class DM3(DMBase):
    """
    Representa a console Yamaha DM3.

    Nesta implementação inicial a classe fornece apenas
    informações institucionais do modelo.

    Futuramente será responsável por implementar todas as
    funcionalidades específicas da DM3, incluindo:

    - mapeamento de canais;
    - controle de ganho;
    - roteamento;
    - cenas;
    - monitoramento de estado;
    - integração com o Console Driver Framework.
    """

    model: str = "DM3"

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



