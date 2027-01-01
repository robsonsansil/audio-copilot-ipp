"""
Audio Copilot

Testes da
PollingConfiguration.
"""

import pytest

from polling.polling_configuration import (
    PollingConfiguration,
)


def test_default_interval_seconds() -> None:
    """
    Deve possuir o
    intervalo padrão.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.interval_seconds
        == 0.100
    )


def test_default_timeout_seconds() -> None:
    """
    Deve possuir o
    timeout padrão.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.timeout_seconds
        == 5.0
    )


def test_default_reconnect_interval() -> None:
    """
    Deve possuir o
    intervalo de
    reconexão padrão.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.reconnect_interval_seconds
        == 2.0
    )


def test_default_max_reconnect_attempts() -> None:
    """
    Deve possuir a
    quantidade padrão
    de reconexões.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.max_reconnect_attempts
        == 10
    )


def test_default_max_batch_size() -> None:
    """
    Deve possuir o
    tamanho padrão
    do batch.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.max_batch_size
        == 50
    )


def test_default_optimizer_interval() -> None:
    """
    Deve possuir o
    intervalo padrão
    do otimizador.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.optimizer_interval
        == 100
    )


def test_default_snapshot_interval() -> None:
    """
    Deve possuir o
    intervalo padrão
    do snapshot.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.snapshot_interval
        == 1
    )


def test_default_heartbeat_interval() -> None:
    """
    Deve possuir o
    intervalo padrão
    do heartbeat.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.heartbeat_interval
        == 1.0
    )


def test_default_enable_batching() -> None:
    """
    Deve iniciar com
    batching
    habilitado.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.enable_batching
        is True
    )


def test_default_enable_optimizer() -> None:
    """
    Deve iniciar com
    optimizer
    habilitado.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.enable_optimizer
        is True
    )


def test_default_enable_reconnect() -> None:
    """
    Deve iniciar com
    reconnect
    habilitado.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.enable_reconnect
        is True
    )


def test_default_enable_timeout() -> None:
    """
    Deve iniciar com
    timeout
    habilitado.
    """

    configuration = (
        PollingConfiguration()
    )

    assert (
        configuration.enable_timeout
        is True
    )


def test_validate_default_configuration() -> None:
    """
    Deve validar a
    configuração
    padrão.
    """

    configuration = (
        PollingConfiguration()
    )

    configuration.validate()


@pytest.mark.parametrize(
    (
        "field",
        "value",
    ),
    [
        (
            "interval_seconds",
            0,
        ),
        (
            "timeout_seconds",
            0,
        ),
        (
            "reconnect_interval_seconds",
            0,
        ),
        (
            "max_reconnect_attempts",
            -1,
        ),
        (
            "max_batch_size",
            0,
        ),
        (
            "optimizer_interval",
            0,
        ),
        (
            "snapshot_interval",
            0,
        ),
        (
            "heartbeat_interval",
            0,
        ),
    ],
)
def test_invalid_configuration(
    field: str,
    value: object,
) -> None:
    """
    Deve rejeitar
    configurações
    inválidas.
    """

    configuration = (
        PollingConfiguration()
    )

    setattr(
        configuration,
        field,
        value,
    )

    with pytest.raises(
        ValueError,
    ):
        configuration.validate()


def test_custom_configuration() -> None:
    """
    Deve aceitar
    configuração
    personalizada.
    """

    configuration = (
        PollingConfiguration(
            interval_seconds=0.050,
            timeout_seconds=3.0,
            reconnect_interval_seconds=1.0,
            max_reconnect_attempts=5,
            max_batch_size=25,
            optimizer_interval=50,
            snapshot_interval=2,
            heartbeat_interval=0.5,
            enable_batching=False,
            enable_optimizer=False,
            enable_reconnect=False,
            enable_timeout=False,
        )
    )

    configuration.validate()

    assert (
        configuration.interval_seconds
        == 0.050
    )

    assert (
        configuration.timeout_seconds
        == 3.0
    )

    assert (
        configuration.reconnect_interval_seconds
        == 1.0
    )

    assert (
        configuration.max_reconnect_attempts
        == 5
    )

    assert (
        configuration.max_batch_size
        == 25
    )

    assert (
        configuration.optimizer_interval
        == 50
    )

    assert (
        configuration.snapshot_interval
        == 2
    )

    assert (
        configuration.heartbeat_interval
        == 0.5
    )

    assert (
        configuration.enable_batching
        is False
    )

    assert (
        configuration.enable_optimizer
        is False
    )

    assert (
        configuration.enable_reconnect
        is False
    )

    assert (
        configuration.enable_timeout
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    configuration = (
        PollingConfiguration()
    )

    assert isinstance(
        configuration,
        PollingConfiguration,
    )


