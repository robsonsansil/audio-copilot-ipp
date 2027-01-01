"""

Audio Copilot



Device Discovery Engine



Console state enumeration.

"""



from enum import Enum





class ConsoleState(str, Enum):

    """

    Representa o estado atual de uma console dentro do

    Device Discovery Engine.



    Este enum descreve o ciclo de vida da console desde

    sua descoberta até sua eventual remoção.



    Futuramente poderá ser utilizado pelo Registry,

    Connection Manager, Health Monitor e Event Bus.

    """



    DISCOVERED = "discovered"

    IDENTIFIED = "identified"

    AVAILABLE = "available"

    CONNECTING = "connecting"

    CONNECTED = "connected"

    DISCONNECTED = "disconnected"

    UNAVAILABLE = "unavailable"

    LOST = "lost"



    def __str__(self) -> str:

        """

        Retorna o valor textual do estado.

        """



        return self.value






