"""

Audio Copilot



Device Discovery Engine



Discovery scheduler.

"""



from dataclasses import dataclass, field



from src.discovery.enums.scan_mode import ScanMode

from src.discovery.scheduler.scheduler_job import SchedulerJob





@dataclass(slots=True)

class DiscoveryScheduler:

    """

    Responsável pelo agendamento das execuções do

    Device Discovery Engine.



    Nesta implementação inicial a classe fornece apenas

    a estrutura institucional do Scheduler.



    Futuramente será responsável por:



    - executar scans periódicos;

    - executar scans automáticos;

    - executar scans sob demanda;

    - controlar intervalos de execução;

    - pausar e retomar agendamentos;

    - integrar-se ao Discovery Engine;

    - publicar eventos de agendamento;

    - manter estatísticas das execuções.

    """



    mode: ScanMode = ScanMode.PERIODIC

    enabled: bool = True

    running: bool = False

    jobs: list[SchedulerJob] = field(default_factory=list)



    def start(self) -> None:

        """

        Inicia o Scheduler.

        """



        self.running = True



    def stop(self) -> None:

        """

        Interrompe o Scheduler.

        """



        self.running = False



    def add_job(self, job: SchedulerJob) -> None:

        """

        Adiciona um trabalho ao Scheduler.

        """



        self.jobs.append(job)



    def clear_jobs(self) -> None:

        """

        Remove todos os trabalhos cadastrados.

        """



        self.jobs.clear()



    def job_count(self) -> int:

        """

        Retorna a quantidade de trabalhos cadastrados.

        """



        return len(self.jobs)



    def is_running(self) -> bool:

        """

        Indica se o Scheduler encontra-se em execução.

        """



        return self.running



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"mode='{self.mode.value}', "

            f"enabled={self.enabled}, "

            f"running={self.running}, "

            f"jobs={len(self.jobs)})"

        )






