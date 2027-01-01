"""

Audio Copilot



Device Discovery Engine



Scheduler statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class SchedulerStatistics:

    """

    Representa as estatísticas de execução do

    Discovery Scheduler.



    Esta implementação inicial fornece apenas

    contadores básicos das execuções agendadas.



    Futuramente esta classe poderá incluir:



    - tempo médio entre execuções;

    - tempo médio de espera;

    - jobs ativos;

    - jobs desabilitados;

    - execuções por modo;

    - histórico de execuções;

    - estatísticas por período.

    """



    scheduled_jobs: int = 0

    executed_jobs: int = 0

    failed_jobs: int = 0

    cancelled_jobs: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de execuções bem-sucedidas.



        Caso nenhum trabalho tenha sido executado,

        retorna 0.0.

        """



        if self.scheduled_jobs == 0:

            return 0.0



        return self.executed_jobs / self.scheduled_jobs



    def failure_rate(self) -> float:

        """

        Retorna a taxa de falhas de execução.



        Caso nenhum trabalho tenha sido agendado,

        retorna 0.0.

        """



        if self.scheduled_jobs == 0:

            return 0.0



        return self.failed_jobs / self.scheduled_jobs



    def cancellation_rate(self) -> float:

        """

        Retorna a taxa de cancelamentos.



        Caso nenhum trabalho tenha sido agendado,

        retorna 0.0.

        """



        if self.scheduled_jobs == 0:

            return 0.0



        return self.cancelled_jobs / self.scheduled_jobs



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"scheduled_jobs={self.scheduled_jobs}, "

            f"executed_jobs={self.executed_jobs}, "

            f"failed_jobs={self.failed_jobs}, "

            f"cancelled_jobs={self.cancelled_jobs})"

        )






