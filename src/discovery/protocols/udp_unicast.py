"""

Audio Copilot



Device Discovery Engine



UDP Unicast discovery protocol.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.protocol_base import (

    ProtocolBase,

)





@dataclass(slots=True)

class UDPUnicastProtocol(ProtocolBase):

    """

    Implementação do protocolo de descoberta via

    UDP Unicast.



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do protocolo.



    Futuramente será responsável por:



    - enviar pacotes UDP Unicast;

    - comunicar-se diretamente com consoles conhecidas;

    - validar disponibilidade dos equipamentos;

    - atualizar informações do Device Registry;

    - gerar estatísticas de comunicação.

    """



    protocol: ProtocolType = ProtocolType.UDP_UNICAST



    def supports_unicast(self) -> bool:

        """

        Indica que este protocolo utiliza Unicast.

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



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"protocol='{self.protocol.value}', "

            f"enabled={self.enabled})"

        )






