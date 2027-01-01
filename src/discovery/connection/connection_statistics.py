"""

Audio Copilot



Device Discovery Engine



Connection statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class ConnectionStatistics:

    """

    Representa as estatísticas de execução do

    Connection Manager.



    Esta implementação inicial fornece apenas

    contadores básicos das operações de conexão.



    Futuramente esta classe poderá incluir:



    - tempo médio de conexão;

    - tempo médio de reconexão;

    - tempo médio online;

    - sessões simultâneas;

    - latência média;

    - perda de pacotes;

    - histórico de conexões.

    """



    connection_attempts: int = 0

    connected: int = 0

    disconnected: int = 0

    failed: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de conexões bem-sucedidas.



        Caso nenhuma tentativa tenha sido realizada,

        retorna 0.0.

        """



        if self.connection_attempts == 0:

            return 0.0



        return self.connected / self.connection_attempts



    def failure_rate(self) -> float:

        """

        Retorna a taxa de falhas de conexão.



        Caso nenhuma tentativa tenha sido realizada,

        retorna 0.0.

        """



        if self.connection_attempts == 0:

            return 0.0



        return self.failed / self.connection_attempts



    def disconnection_rate(self) -> float:

        """

        Retorna a taxa de desconexões.



        Caso nenhuma tentativa tenha sido realizada,

        retorna 0.0.

        """



        if self.connection_attempts == 0:

            return 0.0



        return self.disconnected / self.connection_attempts



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"connection_attempts={self.connection_attempts}, "

            f"connected={self.connected}, "

            f"disconnected={self.disconnected}, "

            f"failed={self.failed})"

        )






