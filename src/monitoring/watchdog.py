"""
Audio Copilot

Watchdog do
Continuous
Monitoring.
"""

from datetime import (
    datetime,
    timedelta,
)

from monitoring.monitoring_state import (
    MonitoringState,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


class Watchdog:
    """
    Responsável por
    verificar se o
    monitoramento
    permanece ativo.

    O Watchdog apenas
    observa o estado
    atual do
    MonitoringStatus.

    Nenhuma ação de
    recuperação é
    executada nesta
    etapa.
    """

    def __init__(
        self,
        status: MonitoringStatus,
        timeout_seconds: float = 5.0,
    ) -> None:
        """
        Inicializa o
        Watchdog.
        """

        self._status = status

        self._timeout = timedelta(
            seconds=timeout_seconds,
        )

    @property
    def status(
        self,
    ) -> MonitoringStatus:
        """
        Retorna o estado
        monitorado.
        """

        return self._status

    @property
    def timeout(
        self,
    ) -> timedelta:
        """
        Retorna o tempo
        máximo permitido
        entre heartbeats.
        """

        return self._timeout

    def is_alive(
        self,
    ) -> bool:
        """
        Verifica se o
        monitoramento
        permanece ativo.
        """

        if (
            self._status.state
            != MonitoringState.RUNNING
        ):
            return False

        heartbeat = (
            self._status.last_heartbeat
        )

        if heartbeat is None:
            return True

        return (
            datetime.now()
            - heartbeat
            <= self._timeout
        )

