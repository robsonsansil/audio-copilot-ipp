"""

Audio Copilot



Device Discovery Engine



Connection information model.

"""



from dataclasses import dataclass



from src.discovery.enums.connection_state import ConnectionState

from src.discovery.enums.protocol_type import ProtocolType





@dataclass(slots=True)

class ConnectionInfo:

    """

    Representa as informações de conexão de uma console

    descoberta pelo Device Discovery Engine.



    Esta implementação inicial fornece apenas os dados

    básicos necessários para identificar uma conexão.



    Futuramente esta classe poderá incluir:



    - latência;

    - heartbeat;

    - perda de pacotes;

    - tempo de conexão;

    - reconexões;

    - estatísticas de tráfego;

    - qualidade da conexão.

    """



    ip_address: str = ""

    port: int = 0

    protocol: ProtocolType = ProtocolType.MANUAL

    state: ConnectionState = ConnectionState.DISCONNECTED



    def endpoint(self) -> str:

        """

        Retorna o endpoint da conexão.

        """



        return f"{self.ip_address}:{self.port}"



    def is_connected(self) -> bool:

        """

        Indica se a console está conectada.

        """



        return self.state == ConnectionState.CONNECTED



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"ip_address='{self.ip_address}', "

            f"port={self.port}, "

            f"protocol='{self.protocol.value}', "

            f"state='{self.state.value}')"

        )






