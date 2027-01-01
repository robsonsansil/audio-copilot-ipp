"""

Audio Copilot



Official Driver Plugin

Duonn



Axios Series base.

"""



from dataclasses import dataclass



from src.official_drivers.duonn.constants import (

    MANUFACTURER,

)





@dataclass(slots=True)

class AxiosBase:

    """

    Classe base para todas as consoles da família

    Duonn Axios Series.



    Esta implementação inicial fornece apenas informações

    institucionais da família.



    Futuramente esta classe será responsável por compartilhar

    funcionalidades comuns entre os modelos Axios 12, Axios 16,

    Axios 24 e Axios 32, incluindo:



    - gerenciamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de cenas;

    - automação;

    - sincronização de parâmetros;

    - comunicação com a console;

    - integração com o Console Driver Framework.

    """



    manufacturer: str = MANUFACTURER

    family: str = "Axios Series"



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



    def supports_usb_recording(self) -> bool:

        """

        Indica suporte à gravação USB.



        Nesta implementação inicial retorna False.

        """



        return False



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"manufacturer='{self.manufacturer}', "

            f"family='{self.family}')"

        )




