"""

Audio Copilot



Device Discovery Engine



Discovery state enumeration.

"""



from enum import Enum





class DiscoveryState(str, Enum):

    """

    Representa o estado do processo de descoberta

    de dispositivos.



    Este enum descreve o ciclo de vida de uma operação

    de scan realizada pelo Device Discovery Engine.



    Futuramente será utilizado pelo Scanner,

    Discovery Scheduler, Engine e Event Bus.

    """



    IDLE = "idle"

    STARTING = "starting"

    SCANNING = "scanning"

    DISCOVERING = "discovering"

    COMPLETED = "completed"

    CANCELLED = "cancelled"

    FAILED = "failed"



    def __str__(self) -> str:

        """

        Retorna o valor textual do estado.

        """



        return self.value






