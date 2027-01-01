"""
Audio Copilot

Gerenciador do
ciclo de vida do
Continuous
Monitoring.
"""

from monitoring.monitoring_state import (
    MonitoringState,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)


class LifecycleManager:
    """
    Responsável por
    controlar o ciclo
    de vida do
    Continuous
    Monitoring.

    Este componente
    altera apenas o
    estado operacional
    do monitoramento.

    Nenhuma lógica de
    monitoramento é
    executada aqui.
    """

    def __init__(
        self,
        status: MonitoringStatus,
    ) -> None:
        """
        Inicializa o
        gerenciador do
        ciclo de vida.
        """

        self._status = status

    @property
    def status(
        self,
    ) -> MonitoringStatus:
        """
        Retorna o estado
        monitorado.
        """

        return self._status

    def initialize(
        self,
    ) -> None:
        """
        Inicializa o
        monitoramento.
        """

        self._status.state = (
            MonitoringState.INITIALIZING
        )

    def start(
        self,
    ) -> None:
        """
        Inicia o
        monitoramento.
        """

        self._status.start()

    def stop(
        self,
    ) -> None:
        """
        Finaliza o
        monitoramento.
        """

        self._status.stop()

    def pause(
        self,
    ) -> None:
        """
        Pausa o
        monitoramento.
        """

        self._status.state = (
            MonitoringState.PAUSED
        )

    def resume(
        self,
    ) -> None:
        """
        Retoma o
        monitoramento.
        """

        self._status.state = (
            MonitoringState.RUNNING
        )

    def reconnect(
        self,
    ) -> None:
        """
        Coloca o
        monitoramento em
        reconexão.
        """

        self._status.state = (
            MonitoringState.RECONNECTING
        )

        self._status.reconnect_count += 1

    def fail(
        self,
        message: str,
    ) -> None:
        """
        Registra uma
        falha durante a
        operação.
        """

        self._status.state = (
            MonitoringState.ERROR
        )

        self._status.last_error = (
            message
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia o estado
        do monitoramento.
        """

        self._status.reset()

