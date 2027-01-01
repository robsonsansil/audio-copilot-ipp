"""
Audio Copilot

Estado atual do
Continuous
Monitoring.
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from monitoring.monitoring_state import (
    MonitoringState,
)


@dataclass(
    slots=True,
)
class MonitoringStatus:
    """
    Representa o
    estado atual do
    Continuous
    Monitoring.
    """

    state: MonitoringState = (
        MonitoringState.STOPPED
    )

    running: bool = (
        False
    )

    cycle_count: int = (
        0
    )

    reconnect_count: int = (
        0
    )

    last_cycle: datetime | None = (
        None
    )

    last_heartbeat: datetime | None = (
        None
    )

    started_at: datetime | None = (
        None
    )

    stopped_at: datetime | None = (
        None
    )

    last_error: str | None = (
        None
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def initialize(
        self,
    ) -> None:
        """
        Coloca o
        monitoramento em
        inicialização.
        """

        self.state = (
            MonitoringState.STARTING
        )

        self.running = (
            False
        )

        self.started_at = (
            None
        )

        self.stopped_at = (
            None
        )

        self.last_error = (
            None
        )

    def start(
        self,
    ) -> None:
        """
        Inicia o
        monitoramento.
        """

        self.state = (
            MonitoringState.RUNNING
        )

        self.running = (
            True
        )

        self.started_at = (
            datetime.now()
        )

        self.stopped_at = (
            None
        )

    def stop(
        self,
    ) -> None:
        """
        Finaliza o
        monitoramento.
        """

        self.state = (
            MonitoringState.STOPPED
        )

        self.running = (
            False
        )

        self.stopped_at = (
            datetime.now()
        )

    def reconnect(
        self,
    ) -> None:
        """
        Coloca o
        monitoramento em
        reconexão.
        """

        self.state = (
            MonitoringState.RECONNECTING
        )

        self.running = (
            False
        )

        self.reconnect_count += (
            1
        )

    def fail(
        self,
        message: str,
    ) -> None:
        """
        Registra uma
        falha.
        """

        self.state = (
            MonitoringState.ERROR
        )

        self.running = (
            False
        )

        self.last_error = (
            message
        )

    def heartbeat(
        self,
    ) -> None:
        """
        Atualiza o
        heartbeat.
        """

        self.last_heartbeat = (
            datetime.now()
        )

    def register_cycle(
        self,
    ) -> None:
        """
        Registra um
        ciclo de
        monitoramento.
        """

        self.cycle_count += (
            1
        )

        self.last_cycle = (
            datetime.now()
        )

    def reset(
        self,
    ) -> None:
        """
        Restaura o
        estado inicial.
        """

        self.state = (
            MonitoringState.STOPPED
        )

        self.running = (
            False
        )

        self.cycle_count = (
            0
        )

        self.reconnect_count = (
            0
        )

        self.last_cycle = (
            None
        )

        self.last_heartbeat = (
            None
        )

        self.started_at = (
            None
        )

        self.stopped_at = (
            None
        )

        self.last_error = (
            None
        )

        self.metadata.clear()

