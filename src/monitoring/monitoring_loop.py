"""
Audio Copilot

Loop principal do
Continuous
Monitoring.
"""

from datetime import (
    datetime,
)

from monitoring.monitoring_scheduler import (
    MonitoringScheduler,
)
from monitoring.monitoring_state import (
    MonitoringState,
)
from monitoring.monitoring_status import (
    MonitoringStatus,
)


class MonitoringLoop:
    """
    Executa o ciclo
    principal do
    Continuous
    Monitoring.
    """

    def __init__(
        self,
        scheduler: MonitoringScheduler,
        status: MonitoringStatus,
    ) -> None:
        """
        Inicializa o
        loop de
        monitoramento.
        """

        self._scheduler = (
            scheduler
        )

        self._status = (
            status
        )

    @property
    def status(
        self,
    ) -> MonitoringStatus:
        """
        Retorna o estado
        atual do
        monitoramento.
        """

        return (
            self._status
        )

    def start(
        self,
    ) -> None:
        """
        Inicia o
        monitoramento.
        """

        self._status.state = (
            MonitoringState.RUNNING
        )

        self._status.running = (
            True
        )

        self._status.started_at = (
            datetime.now()
        )

    def stop(
        self,
    ) -> None:
        """
        Finaliza o
        monitoramento.
        """

        self._status.state = (
            MonitoringState.STOPPED
        )

        self._status.running = (
            False
        )

        self._status.stopped_at = (
            datetime.now()
        )

    def execute_cycle(
        self,
    ) -> None:
        """
        Executa um
        ciclo de
        monitoramento.
        """

        now = (
            datetime.now()
        )

        self._status.cycle_count += (
            1
        )

        self._status.last_cycle = (
            now
        )

        self._scheduler.next_cycle(
            now,
        )

