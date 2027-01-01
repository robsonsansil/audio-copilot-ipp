"""

Audio Copilot



Device Discovery Engine



mDNS discovery protocol.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.protocol_base import (

    ProtocolBase,

)





@dataclass(slots=True)

class MDNSProtocol(ProtocolBase):

    """

    Implementação do protocolo de descoberta via

    mDNS (Multicast DNS).



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do protocolo.



    Futuramente será responsável por:



    - consultar serviços mDNS;

    - localizar consoles compatíveis;

    - resolver nomes de host;

    - obter informações básicas das consoles;

    - alimentar o Device Registry;

    - gerar estatísticas da descoberta.

    """



    protocol: ProtocolType = ProtocolType.MDNS



    def supports_mdns(self) -> bool:

        """

        Indica que este protocolo utiliza mDNS.

        """



        return True



    def supports_multicast(self) -> bool:

        """

        Indica que o protocolo utiliza Multicast.

        """



        return True



    def supports_broadcast(self) -> bool:

        """

        Indica se este protocolo utiliza Broadcast.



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






