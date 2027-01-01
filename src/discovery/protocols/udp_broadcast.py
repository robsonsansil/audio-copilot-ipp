"""

Audio Copilot



Device Discovery Engine



UDP Broadcast discovery protocol.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.protocol_base import (

    ProtocolBase,

)





@dataclass(slots=True)

class UDPBroadcastProtocol(ProtocolBase):

    """

    Implementação do protocolo de descoberta via

    UDP Broadcast.



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do protocolo.



    Futuramente será responsável por:



    - enviar pacotes UDP Broadcast;

    - escutar respostas das consoles;

    - identificar fabricantes compatíveis;

    - coletar informações básicas dos dispositivos;

    - alimentar o Device Registry;

    - gerar estatísticas de descoberta.

    """



    protocol: ProtocolType = ProtocolType.UDP_BROADCAST



    def supports_broadcast(self) -> bool:

        """

        Indica que este protocolo utiliza Broadcast.

        """



        return True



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






