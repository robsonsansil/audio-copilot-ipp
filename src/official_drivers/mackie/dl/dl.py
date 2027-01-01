"""

Audio Copilot



Official Driver Plugin

Mackie



DL console.

"""



from dataclasses import dataclass



from src.official_drivers.mackie.common.dl_base import (

    DLBase,

)





@dataclass(slots=True)

class DL(DLBase):

    """

    Representa a família Mackie DL Series.



    Esta classe representa a linha DL de forma

    genérica, servindo como base institucional para todos os

    modelos da família.



    Futuramente será responsável por implementar

    funcionalidades compartilhadas entre todos os modelos

    DL, incluindo:



    - gerenciamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de snapshots;

    - sincronização de parâmetros;

    - monitoramento em tempo real;

    - integração com o Console Driver Framework.

    """



    model: str = "DL"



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




