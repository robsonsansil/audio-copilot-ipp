"""
Audio Copilot

Motor principal do
Continuous
Monitoring.
"""

from monitoring.heartbeat import (
    Heartbeat,
)

from monitoring.lifecycle_manager import (
    LifecycleManager,
)

from monitoring.monitoring_configuration import (
    MonitoringConfiguration,
)

from monitoring.monitoring_loop import (
    MonitoringLoop,
)

from monitoring.monitoring_scheduler import (
    MonitoringScheduler,
)

from monitoring.monitoring_status import (
    MonitoringStatus,
)

from monitoring.watchdog import (
    Watchdog,
)


class MonitoringCore:
    """
    Coordena todos os
    os componentes do
    Continuous
    Monitoring.
    """

    def __init__(
        self,
        configuration: MonitoringConfiguration | None = None,
    ) -> None:
        """
        Inicializa o
        Monitoring Core.
        """

        self._configuration = (
            configuration
            or MonitoringConfiguration()
        )

        self._status = (
            MonitoringStatus()
        )

        self._scheduler = (
            MonitoringScheduler(
                self._configuration,
            )
        )

        self._loop = (
            MonitoringLoop(
                self._status,
                self._scheduler,
            )
        )

        self._heartbeat = (
            Heartbeat(
                self._status,
            )
        )

        self._watchdog = (
            Watchdog(
                self._status,
            )
        )

        self._lifecycle = (
            LifecycleManager(
                self._status,
            )
        )

    @property
    def configuration(
        self,
    ) -> MonitoringConfiguration:
        """
        Retorna a
        configuração do
        monitoramento.
        """

        return (
            self._configuration
        )

    @property
    def status(
        self,
    ) -> MonitoringStatus:
        """
        Retorna o
        estado atual.
        """

        return (
            self._status
        )

    @property
    def scheduler(
        self,
    ) -> MonitoringScheduler:
        """
        Retorna o
        scheduler.
        """

        return (
            self._scheduler
        )

    @property
    def loop(
        self,
    ) -> MonitoringLoop:
        """
        Retorna o
        loop principal.
        """

        return (
            self._loop
        )

    @property
    def heartbeat(
        self,
    ) -> Heartbeat:
        """
        Retorna o
        Heartbeat.
        """

        return (
            self._heartbeat
        )

    @property
    def watchdog(
        self,
    ) -> Watchdog:
        """
        Retorna o
        Watchdog.
        """

        return (
            self._watchdog
        )

    @property
    def lifecycle(
        self,
    ) -> LifecycleManager:
        """
        Retorna o
        Lifecycle
        Manager.
        """

        return (
            self._lifecycle
        )

    def initialize(
        self,
    ) -> None:
        """
        Inicializa o
        monitoramento.
        """

        self._lifecycle.initialize()

    def start(
        self,
    ) -> None:
        """
        Inicia o
        monitoramento.
        """

        self._lifecycle.start()

    def stop(
        self,
    ) -> None:
        """
        Finaliza o
        monitoramento.
        """

        self._lifecycle.stop()

    def reconnect(
        self,
    ) -> None:
        """
        Entra em modo
        de reconexão.
        """

        self._lifecycle.reconnect()

    def fail(
        self,
        message: str,
    ) -> None:
        """
        Registra uma
        falha.
        """

        self._lifecycle.fail(
            message,
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia todo
        o monitoramento.
        """

        self._lifecycle.reset()

