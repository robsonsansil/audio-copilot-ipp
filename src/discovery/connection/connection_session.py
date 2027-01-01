"""

Audio Copilot



Device Discovery Engine



Connection session.

"""



from dataclasses import dataclass



from src.discovery.enums.connection_state import (

    ConnectionState,

)

from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





@dataclass(slots=True)

class ConnectionSession:

    """

    Representa uma sessão de conexão entre o

    Audio Copilot e uma console descoberta.



    Esta implementação inicial reúne apenas as

    informações básicas de uma sessão ativa.



    Futuramente esta classe poderá incluir:



    - horário de início da sessão;

    - horário do último heartbeat;

    - latência;

    - perda de pacotes;

    - estatísticas de tráfego;

    - tempo online;

    - autenticação;

    - informações do driver utilizado.

    """



    device: DiscoveredDevice | None = None

    state: ConnectionState = ConnectionState.DISCONNECTED



    def is_active(self) -> bool:

        """

        Indica se a sessão encontra-se ativa.

        """



        return self.state == ConnectionState.CONNECTED



    def endpoint(self) -> str:

        """

        Retorna o endpoint da sessão.



        Caso não exista dispositivo associado,

        retorna uma string vazia.

        """



        if self.device is None:

            return ""



        return self.device.endpoint()



    def connect(self) -> None:

        """

        Marca a sessão como conectada.

        """



        self.state = ConnectionState.CONNECTED



    def disconnect(self) -> None:

        """

        Encerra a sessão.

        """



        self.state = ConnectionState.DISCONNECTED



    def reset(self) -> None:

        """

        Reinicia a sessão.

        """



        self.device = None

        self.state = ConnectionState.DISCONNECTED



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"endpoint='{self.endpoint()}', "

            f"state='{self.state.value}')"

        )






