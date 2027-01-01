"""
Audio Copilot

Agendador do
Continuous
Monitoring.
"""

from datetime import (
    datetime,
    timedelta,
)

from monitoring.monitoring_configuration import (
    MonitoringConfiguration,
)


class MonitoringScheduler:
    """
    Responsável pelo
    agendamento dos
    ciclos de
    monitoramento.
    """

    def __init__(
        self,
        configuration: MonitoringConfiguration,
    ) -> None:
        """
        Inicializa o
        agendador.
        """

        self._configuration = (
            configuration
        )

    @property
    def interval(
        self,
    ) -> float:
        """
        Retorna o
        intervalo entre
        os ciclos.
        """

        return (
            self._configuration.interval
        )

    def next_cycle(
        self,
        timestamp: datetime,
    ) -> datetime:
        """
        Calcula o
        próximo ciclo.
        """

        return (
            timestamp
            + timedelta(
                seconds=(
                    self.interval
                ),
            )
        )

