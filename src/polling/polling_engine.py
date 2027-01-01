"""
Audio Copilot

Motor principal do
Polling Engine.

Coordena todos os
componentes da
infraestrutura de
polling.
"""

from polling.console_snapshot import (
    ConsoleSnapshot,
)
from polling.polling_batch import (
    PollingBatch,
)
from polling.polling_configuration import (
    PollingConfiguration,
)
from polling.polling_optimizer import (
    PollingOptimizer,
)
from polling.polling_reconnect import (
    PollingReconnect,
)
from polling.polling_state import (
    PollingState,
)
from polling.polling_status import (
    PollingStatus,
)
from polling.polling_timeout import (
    PollingTimeout,
)
from polling.polling_timer import (
    PollingTimer,
)


class PollingEngine:
    """
    Coordena todos os
    componentes do
    Polling Engine.
    """

    def __init__(
        self,
        configuration: PollingConfiguration,
    ) -> None:
        """
        Inicializa o
        Polling Engine.
        """

        self._configuration = (
            configuration
        )

        self._status = (
            PollingStatus()
        )

        self._timer = (
            PollingTimer(
                configuration.interval_seconds,
            )
        )

        self._timeout = (
            PollingTimeout(
                configuration.timeout_seconds,
            )
        )

        self._batch = (
            PollingBatch()
        )

        self._optimizer = (
            PollingOptimizer()
        )

        self._reconnect = (
            PollingReconnect()
        )

        self._snapshot = (
            ConsoleSnapshot()
        )

    @property
    def configuration(
        self,
    ) -> PollingConfiguration:
        """
        Retorna a
        configuração.
        """

        return (
            self._configuration
        )

    @property
    def status(
        self,
    ) -> PollingStatus:
        """
        Retorna o
        status atual.
        """

        return (
            self._status
        )

    @property
    def timer(
        self,
    ) -> PollingTimer:
        """
        Retorna o
        temporizador.
        """

        return (
            self._timer
        )

    @property
    def timeout(
        self,
    ) -> PollingTimeout:
        """
        Retorna o
        controlador de
        timeout.
        """

        return (
            self._timeout
        )

    @property
    def batch(
        self,
    ) -> PollingBatch:
        """
        Retorna o
        agrupador de
        comandos.
        """

        return (
            self._batch
        )

    @property
    def optimizer(
        self,
    ) -> PollingOptimizer:
        """
        Retorna o
        otimizador de
        consultas.
        """

        return (
            self._optimizer
        )

    @property
    def reconnect(
        self,
    ) -> PollingReconnect:
        """
        Retorna o
        controlador de
        reconexão.
        """

        return (
            self._reconnect
        )

    @property
    def snapshot(
        self,
    ) -> ConsoleSnapshot:
        """
        Retorna o
        snapshot atual.
        """

        return (
            self._snapshot
        )

    @property
    def state(
        self,
    ) -> PollingState:
        """
        Retorna o
        estado atual.
        """

        return (
            self._status.state
        )

    def start(
        self,
    ) -> None:
        """
        Inicia o
        Polling Engine.
        """

        self._status.start()

    def stop(
        self,
    ) -> None:
        """
        Finaliza o
        Polling Engine.
        """

        self._status.stop()

    def reconnect_now(
        self,
    ) -> None:
        """
        Solicita uma
        reconexão.
        """

        self._status.reconnect()

        self._reconnect.register_attempt()

    def register_cycle(
        self,
    ) -> None:
        """
        Registra um
        novo ciclo de
        polling.
        """

        self._status.register_poll()

        self._timer.mark_execution()

    def update_snapshot(
        self,
        snapshot: ConsoleSnapshot,
    ) -> None:
        """
        Atualiza o
        snapshot mais
        recente.
        """

        self._snapshot = (
            snapshot
        )

    def reset(
        self,
    ) -> None:
        """
        Restaura o
        estado inicial.
        """

        self._status.reset()

        self._timer.reset()

        self._timeout.reset()

        self._batch.clear()

        self._optimizer.reset()

        self._reconnect.reset()

        self._snapshot.clear()

