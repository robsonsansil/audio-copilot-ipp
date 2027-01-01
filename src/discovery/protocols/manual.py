"""

Audio Copilot



Device Discovery Engine



Manual discovery protocol.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.protocol_base import (

    ProtocolBase,

)





@dataclass(slots=True)

class ManualProtocol(ProtocolBase):

    """

    Implementação do protocolo de descoberta manual.



    Este protocolo é utilizado quando o usuário informa

    explicitamente os dados de uma console (IP, porta ou

    outras informações), dispensando qualquer mecanismo

    automático de descoberta na rede.



    Futuramente será responsável por:



    - validar endereços IP informados pelo usuário;

    - validar portas de comunicação;

    - criar dispositivos manualmente;

    - solicitar identificação da console;

    - integrar-se ao Device Registry;

    - iniciar conexões diretamente com a console.

    """



    protocol: ProtocolType = ProtocolType.MANUAL



    def supports_manual_registration(self) -> bool:

        """

        Indica que o protocolo suporta cadastro manual.

        """



        return True



    def supports_broadcast(self) -> bool:

        """

        Indica se este protocolo utiliza Broadcast.



        Nesta implementação inicial retorna False.

        """



        return False



    def supports_multicast(self) -> bool:

        """

        Indica se este protocolo utiliza Multicast.



        Nesta implementação inicial retorna False.

        """



        return False



    def supports_unicast(self) -> bool:

        """

        Indica se este protocolo utiliza Unicast.



        Nesta implementação inicial retorna False.

        """



        return False



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"protocol='{self.protocol.value}', "

            f"enabled={self.enabled})"

        )






