"""

Audio Copilot



Official Driver Plugin

Waves



eMotion LV1 console.

"""



from dataclasses import dataclass



from src.official_drivers.waves.common.emotion_lv1_base import (

    EMotionLV1Base,

)





@dataclass(slots=True)

class EMotionLV1(EMotionLV1Base):

    """

    Representa a família Waves eMotion LV1.



    Esta classe representa a linha eMotion LV1 de forma

    genérica, servindo como base institucional para todos os

    modelos da família.



    Futuramente será responsável por implementar

    funcionalidades compartilhadas entre todos os modelos

    eMotion LV1, incluindo:



    - gerenciamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de snapshots;

    - sincronização de parâmetros;

    - monitoramento em tempo real;

    - integração com o Console Driver Framework.

    """



    model: str = "eMotion LV1"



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




