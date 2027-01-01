"""

Audio Copilot



Device Discovery Engine



Scan mode enumeration.

"""



from enum import Enum





class ScanMode(str, Enum):

    """

    Representa os modos de execução do processo de

    descoberta de dispositivos.



    Cada modo define como e quando o Device Discovery

    Engine realizará a busca por consoles na rede.



    Futuramente este enum será utilizado pelo

    Discovery Scheduler, Scanner e Engine.

    """



    MANUAL = "manual"

    AUTOMATIC = "automatic"

    PERIODIC = "periodic"

    ON_DEMAND = "on_demand"



    def __str__(self) -> str:

        """

        Retorna o valor textual do modo de scan.

        """



        return self.value






