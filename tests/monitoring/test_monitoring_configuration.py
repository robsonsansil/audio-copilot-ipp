"""
Audio Copilot

Testes da
MonitoringConfiguration.
"""

from monitoring.monitoring_configuration import (
    MonitoringConfiguration,
)


def test_default_interval() -> None:
    """
    Deve possuir o
    intervalo padrão.
    """

    configuration = (
        MonitoringConfiguration()
    )

    assert (
        configuration.interval
        == 0.100
    )


def test_default_heartbeat_interval() -> None:
    """
    Deve possuir o
    heartbeat padrão.
    """

    configuration = (
        MonitoringConfiguration()
    )

    assert (
        configuration.heartbeat_interval
        == 1.000
    )


def test_default_watchdog_timeout() -> None:
    """
    Deve possuir o
    timeout padrão.
    """

    configuration = (
        MonitoringConfiguration()
    )

    assert (
        configuration.watchdog_timeout
        == 5.000
    )


def test_default_auto_reconnect() -> None:
    """
    Deve habilitar a
    reconexão automática.
    """

    configuration = (
        MonitoringConfiguration()
    )

    assert (
        configuration.auto_reconnect
        is True
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    configuration = (
        MonitoringConfiguration()
    )

    assert (
        configuration.enabled
        is True
    )


def test_custom_values() -> None:
    """
    Deve permitir
    valores
    personalizados.
    """

    configuration = (
        MonitoringConfiguration(
            interval=0.250,
            heartbeat_interval=2.000,
            watchdog_timeout=10.000,
            auto_reconnect=False,
            enabled=False,
        )
    )

    assert (
        configuration.interval
        == 0.250
    )

    assert (
        configuration.heartbeat_interval
        == 2.000
    )

    assert (
        configuration.watchdog_timeout
        == 10.000
    )

    assert (
        configuration.auto_reconnect
        is False
    )

    assert (
        configuration.enabled
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    configuration = (
        MonitoringConfiguration()
    )

    assert isinstance(
        configuration,
        MonitoringConfiguration,
    )


