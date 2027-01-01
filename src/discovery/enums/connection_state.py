"""

Audio Copilot



Device Discovery Engine



Connection state enumeration.

"""



from enum import Enum





class ConnectionState(str, Enum):

    """

    Representa o estado da conexão entre o Audio Copilot

    e uma console de áudio.



    Este enum descreve todo o ciclo de vida da conexão,

    permitindo que outros componentes da plataforma

    acompanhem o status atual da comunicação.



    Futuramente será utilizado pelo Connection Manager,

    Health Monitor, Official Drivers e Event Bus.

    """



    DISCONNECTED = "disconnected"

    CONNECTING = "connecting"

    CONNECTED = "connected"

    RECONNECTING = "reconnecting"

    TIMEOUT = "timeout"

    FAILED = "failed"

    CLOSED = "closed"



    def __str__(self) -> str:

        """

        Retorna o valor textual do estado.

        """



        return self.value






