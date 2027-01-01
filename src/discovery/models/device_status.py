"""

Audio Copilot



Device Discovery Engine



Device status model.

"""



from dataclasses import dataclass



from src.discovery.enums.connection_state import ConnectionState

from src.discovery.enums.console_state import ConsoleState

from src.discovery.enums.discovery_state import DiscoveryState





@dataclass(slots=True)

class DeviceStatus:

    """

    Representa o estado atual de uma console dentro do

    Device Discovery Engine.



    Esta implementação inicial reúne os principais

    estados utilizados durante o ciclo de vida da

    descoberta e gerenciamento de dispositivos.



    Futuramente esta classe poderá incluir:



    - horário da última descoberta;

    - horário do último heartbeat;

    - qualidade da conexão;

    - latência;

    - perda de pacotes;

    - tempo online;

    - motivo da desconexão.

    """



    console_state: ConsoleState = ConsoleState.DISCOVERED

    discovery_state: DiscoveryState = DiscoveryState.IDLE

    connection_state: ConnectionState = ConnectionState.DISCONNECTED



    def is_connected(self) -> bool:

        """

        Indica se a console encontra-se conectada.

        """



        return self.connection_state == ConnectionState.CONNECTED



    def is_discovered(self) -> bool:

        """

        Indica se a console já foi descoberta.

        """



        return self.console_state != ConsoleState.LOST



    def is_scanning(self) -> bool:

        """

        Indica se existe um processo de descoberta em andamento.

        """



        return self.discovery_state in (

            DiscoveryState.STARTING,

            DiscoveryState.SCANNING,

            DiscoveryState.DISCOVERING,

        )



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"console_state='{self.console_state.value}', "

            f"discovery_state='{self.discovery_state.value}', "

            f"connection_state='{self.connection_state.value}')"

        )






