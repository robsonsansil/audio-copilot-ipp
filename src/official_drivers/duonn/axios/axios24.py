"""

Audio Copilot



Official Driver Plugin

Duonn



Axios 24 console.

"""



from dataclasses import dataclass



from src.official_drivers.duonn.common.axios_base import (

    AxiosBase,

)





@dataclass(slots=True)

class Axios24(AxiosBase):

    """

    Representa a console Duonn Axios 24.



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do modelo.



    Futuramente será responsável por implementar todas as

    funcionalidades específicas da Axios 24, incluindo:



    - mapeamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de cenas;

    - sincronização de parâmetros;

    - monitoramento em tempo real;

    - integração com o Console Driver Framework.

    """



    model: str = "Axios 24"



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




