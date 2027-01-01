"""

Audio Copilot



Official Driver Plugin

Avid



VENUE console.

"""



from dataclasses import dataclass



from src.official_drivers.avid.common.venue_base import (

    VenueBase,

)





@dataclass(slots=True)

class Venue(VenueBase):

    """

    Representa a família Avid VENUE Series.



    Esta classe representa a linha VENUE de forma genérica,

    servindo como base institucional para todos os modelos

    da família.



    Futuramente será responsável por implementar

    funcionalidades compartilhadas entre todos os modelos

    VENUE, incluindo:



    - gerenciamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de snapshots;

    - sincronização de parâmetros;

    - monitoramento em tempo real;

    - integração com o Console Driver Framework.

    """



    model: str = "VENUE"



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




