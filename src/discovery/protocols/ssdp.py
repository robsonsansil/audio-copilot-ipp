"""

Audio Copilot



Device Discovery Engine



SSDP discovery protocol.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.protocol_base import (

    ProtocolBase,

)





@dataclass(slots=True)

class SSDPProtocol(ProtocolBase):

    """

    Implementação do protocolo de descoberta via

    SSDP (Simple Service Discovery Protocol).



    Nesta implementação inicial a classe fornece apenas

    informações institucionais do protocolo.



    Futuramente será responsável por:



    - enviar requisições M-SEARCH;

    - localizar dispositivos UPnP compatíveis;

    - interpretar respostas SSDP;

    - identificar consoles suportadas;

    - alimentar o Device Registry;

    - gerar estatísticas da descoberta.

    """



    protocol: ProtocolType = ProtocolType.SSDP



    def supports_ssdp(self) -> bool:

        """

        Indica que este protocolo utiliza SSDP.

        """



        return True



    def supports_multicast(self) -> bool:

        """

        Indica que este protocolo utiliza Multicast.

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






