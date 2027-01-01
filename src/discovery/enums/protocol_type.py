"""

Audio Copilot



Device Discovery Engine



Protocol type enumeration.

"""



from enum import Enum





class ProtocolType(str, Enum):

    """

    Representa os protocolos suportados pelo

    Device Discovery Engine.



    Cada protocolo descreve um mecanismo utilizado

    para localizar, identificar ou comunicar-se com

    consoles de áudio compatíveis.



    Futuramente este enum será utilizado pelo Scanner,

    Protocols, Driver Resolver e Official Drivers.

    """



    UDP_BROADCAST = "udp_broadcast"

    UDP_UNICAST = "udp_unicast"

    MULTICAST = "multicast"

    MDNS = "mdns"

    SSDP = "ssdp"

    MANUAL = "manual"

    PROPRIETARY = "proprietary"



    def __str__(self) -> str:

        """

        Retorna o valor textual do protocolo.

        """



        return self.value






