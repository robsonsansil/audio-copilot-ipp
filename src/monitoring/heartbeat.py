"""
Audio Copilot

Heartbeat do
Continuous
Monitoring.
"""

from datetime import (
    datetime,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


class Heartbeat:
    """
    Responsável por
    atualizar o sinal
    de vida do
    Continuous
    Monitoring.
    """

    def __init__(
        self,
        status: MonitoringStatus,
    ) -> None:
        """
        Inicializa o
        Heartbeat.
        """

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

    def update(
        self,
    ) -> None:
        """
        Atualiza o
        heartbeat do
        monitoramento.
        """

        self._status.last_heartbeat = (
            datetime.now()
        )

