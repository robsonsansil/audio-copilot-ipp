"""

Audio Copilot



Device Discovery Engine



Scheduler job.

"""



from dataclasses import dataclass



from src.discovery.enums.scan_mode import ScanMode





@dataclass(slots=True)

class SchedulerJob:

    """

    Representa um trabalho agendado pelo

    Discovery Scheduler.



    Esta implementação inicial reúne apenas as

    informações básicas de um agendamento.



    Futuramente esta classe poderá incluir:



    - horário da próxima execução;

    - horário da última execução;

    - intervalo entre execuções;

    - prioridade;

    - quantidade de execuções;

    - limite de tentativas;

    - políticas de repetição;

    - histórico de execuções.

    """



    name: str = ""

    mode: ScanMode = ScanMode.PERIODIC

    enabled: bool = True



    def enable(self) -> None:

        """

        Habilita o trabalho.

        """



        self.enabled = True



    def disable(self) -> None:

        """

        Desabilita o trabalho.

        """



        self.enabled = False



    def is_enabled(self) -> bool:

        """

        Indica se o trabalho encontra-se habilitado.

        """



        return self.enabled



    def has_name(self) -> bool:

        """

        Indica se o trabalho possui um nome definido.

        """



        return bool(self.name)



    def reset(self) -> None:

        """

        Reinicia o trabalho para o estado padrão.

        """



        self.name = ""

        self.mode = ScanMode.PERIODIC

        self.enabled = True



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"name='{self.name}', "

            f"mode='{self.mode.value}', "

            f"enabled={self.enabled})"

        )






