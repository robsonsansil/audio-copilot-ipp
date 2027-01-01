"""

Audio Copilot



Official Driver Plugin

DiGiCo



Quantum 225 console.

"""



from dataclasses import dataclass



from src.official_drivers.digico.common.quantum_base import (

    QuantumBase,

)





@dataclass(slots=True)

class Quantum225(QuantumBase):

    """

    Representa a console DiGiCo Quantum225.



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do modelo.



    Futuramente será responsável por implementar todas as

    funcionalidades específicas da Quantum225, incluindo:



    - mapeamento de canais;

    - controle de ganho;

    - roteamento;

    - gerenciamento de cenas;

    - sincronização de parâmetros;

    - monitoramento em tempo real;

    - integração com o Console Driver Framework.

    """



    model: str = "Quantum225"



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




