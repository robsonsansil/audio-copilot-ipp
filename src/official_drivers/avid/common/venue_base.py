"""

Audio Copilot



Official Driver Plugin

Avid



VENUE Series base.

"""



from dataclasses import dataclass



from src.official_drivers.avid.constants import (

    MANUFACTURER,

)





@dataclass(slots=True)

class VenueBase:

    """

    Classe base para todas as consoles da família

    Avid VENUE Series.



    Esta implementação inicial fornece apenas informações

    institucionais da família.



    Futuramente esta classe será responsável por compartilhar

    funcionalidades comuns entre os modelos VENUE,

    S3L, SC48 e S6L, incluindo:



    - gerenciamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de snapshots;

    - automação;

    - sincronização de parâmetros;

    - comunicação com a console;

    - integração com o Console Driver Framework.

    """



    manufacturer: str = MANUFACTURER

    family: str = "VENUE Series"



    def family_name(self) -> str:

        """

        Retorna o nome da família.

        """



        return self.family



    def supports_remote_control(self) -> bool:

        """

        Indica suporte ao controle remoto.



        Nesta implementação inicial retorna False.

        """



        return False



    def supports_recording(self) -> bool:

        """

        Indica suporte à gravação.



        Nesta implementação inicial retorna False.

        """



        return False



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"manufacturer='{self.manufacturer}', "

            f"family='{self.family}')"

        )




