"""

Audio Copilot



Device Discovery Engine



Engine statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class EngineStatistics:

    """

    Representa as estatísticas de execução do

    Device Discovery Engine.



    Esta implementação inicial fornece apenas

    contadores básicos da execução do Engine.



    Futuramente esta classe poderá incluir:



    - tempo médio de descoberta;

    - tempo médio por protocolo;

    - dispositivos encontrados por fabricante;

    - dispositivos encontrados por modelo;

    - taxa de sucesso das descobertas;

    - histórico de execuções;

    - estatísticas de desempenho;

    - métricas de utilização dos protocolos.

    """



    executions: int = 0

    successful: int = 0

    failed: int = 0

    cancelled: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de execuções bem-sucedidas.



        Caso nenhuma execução tenha sido realizada,

        retorna 0.0.

        """



        if self.executions == 0:

            return 0.0



        return self.successful / self.executions



    def failure_rate(self) -> float:

        """

        Retorna a taxa de execuções com falha.



        Caso nenhuma execução tenha sido realizada,

        retorna 0.0.

        """



        if self.executions == 0:

            return 0.0



        return self.failed / self.executions



    def cancellation_rate(self) -> float:

        """

        Retorna a taxa de execuções canceladas.



        Caso nenhuma execução tenha sido realizada,

        retorna 0.0.

        """



        if self.executions == 0:

            return 0.0



        return self.cancelled / self.executions



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"executions={self.executions}, "

            f"successful={self.successful}, "

            f"failed={self.failed}, "

            f"cancelled={self.cancelled})"

        )






