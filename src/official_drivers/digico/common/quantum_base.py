"""

Audio Copilot



Official Driver Plugin

DiGiCo



Quantum Series base.

"""



from dataclasses import dataclass



from src.official_drivers.digico.constants import (

    MANUFACTURER,

)





@dataclass(slots=True)

class QuantumBase:

    """

    Classe base para todas as consoles da família

    DiGiCo Quantum Series.



    Esta implementação inicial fornece apenas informações

    institucionais da família.



    Futuramente esta classe será responsável por compartilhar

    funcionalidades comuns entre os modelos Quantum,

    Quantum225, Quantum338 e Quantum852, incluindo:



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

    family: str = "Quantum Series"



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




