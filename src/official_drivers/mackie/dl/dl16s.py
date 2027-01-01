"""

Audio Copilot



Official Driver Plugin

Mackie



DL16S console.

"""



from dataclasses import dataclass



from src.official_drivers.mackie.common.dl_base import (

    DLBase,

)





@dataclass(slots=True)

class DL16S(DLBase):

    """

    Representa a console Mackie DL16S.



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do modelo.



    Futuramente será responsável por implementar todas as

    funcionalidades específicas da DL16S, incluindo:



    - mapeamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de snapshots;

    - sincronização de parâmetros;

    - monitoramento em tempo real;

    - integração com o Console Driver Framework.

    """



    model: str = "DL16S"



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




