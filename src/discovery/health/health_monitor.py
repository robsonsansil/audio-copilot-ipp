"""

Audio Copilot



Device Discovery Engine



Health monitor.

"""



from dataclasses import dataclass, field



from src.discovery.health.health_report import HealthReport





@dataclass(slots=True)

class HealthMonitor:

    """

    Responsável pelo monitoramento da saúde das

    consoles descobertas pelo Device Discovery Engine.



    Nesta implementação inicial a classe fornece apenas

    a estrutura institucional do Health Monitor.



    Futuramente será responsável por:



    - monitorar disponibilidade das consoles;

    - verificar heartbeats;

    - medir latência;

    - detectar perda de pacotes;

    - identificar desconexões;

    - alimentar o Connection Manager;

    - publicar eventos de saúde;

    - gerar estatísticas do monitoramento.

    """



    enabled: bool = True

    monitoring: bool = False

    reports: list[HealthReport] = field(default_factory=list)



    def start(self) -> None:

        """

        Inicia o monitoramento.

        """



        self.monitoring = True



    def stop(self) -> None:

        """

        Interrompe o monitoramento.

        """



        self.monitoring = False



    def add_report(self, report: HealthReport) -> None:

        """

        Adiciona um relatório de saúde.

        """



        self.reports.append(report)



    def clear_reports(self) -> None:

        """

        Remove todos os relatórios armazenados.

        """



        self.reports.clear()



    def report_count(self) -> int:

        """

        Retorna a quantidade de relatórios armazenados.

        """



        return len(self.reports)



    def is_monitoring(self) -> bool:

        """

        Indica se o monitor encontra-se em execução.

        """



        return self.monitoring



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"enabled={self.enabled}, "

            f"monitoring={self.monitoring}, "

            f"reports={len(self.reports)})"

        )






