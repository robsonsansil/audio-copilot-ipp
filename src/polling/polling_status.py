"""
Audio Copilot

Estado atual do
Polling Engine.
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from polling.polling_state import (
    PollingState,
)


@dataclass(
    slots=True,
)
class PollingStatus:
    """
    Representa o
    estado atual do
    Polling Engine.
    """

    state: PollingState = (
        PollingState.STOPPED
    )

    running: bool = (
        False
    )

    poll_count: int = (
        0
    )

    batch_count: int = (
        0
    )

    timeout_count: int = (
        0
    )

    reconnect_count: int = (
        0
    )

    last_poll: datetime | None = (
        None
    )

    last_batch: datetime | None = (
        None
    )

    last_timeout: datetime | None = (
        None
    )

    last_reconnect: datetime | None = (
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
        Polling Engine
        em inicialização.
        """

        self.state = (
            PollingState.STARTING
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
        Polling Engine.
        """

        self.state = (
            PollingState.RUNNING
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
        Polling Engine.
        """

        self.state = (
            PollingState.STOPPED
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
        Polling Engine
        em reconexão.
        """

        self.state = (
            PollingState.RECONNECTING
        )

        self.running = (
            False
        )

        self.reconnect_count += (
            1
        )

        self.last_reconnect = (
            datetime.now()
        )

    def timeout(
        self,
    ) -> None:
        """
        Registra um
        timeout.
        """

        self.state = (
            PollingState.TIMEOUT
        )

        self.timeout_count += (
            1
        )

        self.last_timeout = (
            datetime.now()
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
            PollingState.ERROR
        )

        self.running = (
            False
        )

        self.last_error = (
            message
        )

    def register_poll(
        self,
    ) -> None:
        """
        Registra uma
        leitura do
        console.
        """

        self.poll_count += (
            1
        )

        self.last_poll = (
            datetime.now()
        )

    def register_batch(
        self,
    ) -> None:
        """
        Registra um
        batch enviado.
        """

        self.batch_count += (
            1
        )

        self.last_batch = (
            datetime.now()
        )

    def pause(
        self,
    ) -> None:
        """
        Pausa o
        Polling Engine.
        """

        self.state = (
            PollingState.PAUSED
        )

        self.running = (
            False
        )

    def reset(
        self,
    ) -> None:
        """
        Restaura o
        estado inicial.
        """

        self.state = (
            PollingState.STOPPED
        )

        self.running = (
            False
        )

        self.poll_count = (
            0
        )

        self.batch_count = (
            0
        )

        self.timeout_count = (
            0
        )

        self.reconnect_count = (
            0
        )

        self.last_poll = (
            None
        )

        self.last_batch = (
            None
        )

        self.last_timeout = (
            None
        )

        self.last_reconnect = (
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

