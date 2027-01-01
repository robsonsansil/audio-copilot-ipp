"""
Audio Copilot

Official Driver Plugin
Yamaha

DM7 console.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.common.dm_base import (
    DMBase,
)


@dataclass(slots=True)
class DM7(DMBase):
    """
    Representa a console Yamaha DM7.

    Nesta implementação inicial a classe fornece apenas
    informações institucionais do modelo.

    Futuramente será responsável por implementar todas as
    funcionalidades específicas da DM7, incluindo:

    - mapeamento de canais;
    - controle de ganho;
    - roteamento;
    - gerenciamento de cenas;
    - sincronização de parâmetros;
    - monitoramento em tempo real;
    - integração com o Console Driver Framework.
    """

    model: str = "DM7"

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



