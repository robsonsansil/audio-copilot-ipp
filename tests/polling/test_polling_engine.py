"""
Audio Copilot

Testes do
PollingEngine.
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
from polling.polling_engine import (
    PollingEngine,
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


def test_create_engine() -> None:
    """
    Deve criar uma
    instância válida.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine,
        PollingEngine,
    )


def test_configuration_property() -> None:
    """
    Deve retornar a
    configuração.
    """

    configuration = (
        PollingConfiguration()
    )

    engine = (
        PollingEngine(
            configuration,
        )
    )

    assert (
        engine.configuration
        is configuration
    )


def test_status_property() -> None:
    """
    Deve retornar o
    status.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.status,
        PollingStatus,
    )


def test_timer_property() -> None:
    """
    Deve retornar o
    timer.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.timer,
        PollingTimer,
    )


def test_timeout_property() -> None:
    """
    Deve retornar o
    timeout.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.timeout,
        PollingTimeout,
    )


def test_batch_property() -> None:
    """
    Deve retornar o
    batch.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.batch,
        PollingBatch,
    )


def test_optimizer_property() -> None:
    """
    Deve retornar o
    optimizer.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.optimizer,
        PollingOptimizer,
    )


def test_reconnect_property() -> None:
    """
    Deve retornar o
    reconnect.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.reconnect,
        PollingReconnect,
    )


def test_snapshot_property() -> None:
    """
    Deve retornar o
    snapshot.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert isinstance(
        engine.snapshot,
        ConsoleSnapshot,
    )


def test_initial_state() -> None:
    """
    Deve iniciar no
    estado STOPPED.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    assert (
        engine.state
        == PollingState.STOPPED
    )


def test_start() -> None:
    """
    Deve iniciar o
    polling.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    engine.start()

    assert (
        engine.state
        == PollingState.RUNNING
    )


def test_stop() -> None:
    """
    Deve finalizar o
    polling.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    engine.start()

    engine.stop()

    assert (
        engine.state
        == PollingState.STOPPED
    )


def test_reconnect_now() -> None:
    """
    Deve solicitar
    uma reconexão.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    engine.reconnect_now()

    assert (
        engine.state
        == PollingState.RECONNECTING
    )

    assert (
        engine.reconnect.attempts
        == 1
    )


def test_register_cycle() -> None:
    """
    Deve registrar um
    ciclo de
    polling.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    engine.register_cycle()

    assert (
        engine.status.poll_count
        == 1
    )

    assert (
        engine.timer.last_execution
        is not None
    )


def test_update_snapshot() -> None:
    """
    Deve atualizar o
    snapshot atual.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    snapshot = (
        ConsoleSnapshot()
    )

    snapshot.channels[
        "CH01"
    ] = object()

    engine.update_snapshot(
        snapshot,
    )

    assert (
        engine.snapshot
        is snapshot
    )


def test_reset() -> None:
    """
    Deve restaurar o
    estado inicial.
    """

    engine = (
        PollingEngine(
            PollingConfiguration(),
        )
    )

    engine.start()

    engine.register_cycle()

    engine.reconnect_now()

    engine.snapshot.channels[
        "CH01"
    ] = object()

    engine.reset()

    assert (
        engine.state
        == PollingState.STOPPED
    )

    assert (
        engine.status.poll_count
        == 0
    )

    assert (
        engine.reconnect.attempts
        == 0
    )

    assert (
        engine.snapshot.channels
        == {}
    )

    assert (
        engine.timer.last_execution
        is None
    )


