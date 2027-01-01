"""
Tests

Official Driver Plugin
Yamaha

Heartbeat manager.
"""

from src.official_drivers.yamaha.heartbeat import (
    YamahaHeartbeat,
)
from src.official_drivers.yamaha.session import (
    YamahaSession,
)


def test_should_create_heartbeat() -> None:
    """
    Deve criar o heartbeat.
    """

    heartbeat = YamahaHeartbeat()

    assert isinstance(heartbeat, YamahaHeartbeat)


def test_should_create_session() -> None:
    """
    Deve criar uma sessão automaticamente.
    """

    heartbeat = YamahaHeartbeat()

    assert isinstance(heartbeat.session, YamahaSession)


def test_should_start_heartbeat() -> None:
    """
    Deve iniciar o heartbeat.
    """

    heartbeat = YamahaHeartbeat()

    heartbeat.start()

    assert heartbeat.is_running() is True
    assert heartbeat.session.is_active() is True


def test_should_stop_heartbeat() -> None:
    """
    Deve interromper o heartbeat.
    """

    heartbeat = YamahaHeartbeat()

    heartbeat.start()
    heartbeat.stop()

    assert heartbeat.is_running() is False


def test_should_return_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    heartbeat = YamahaHeartbeat()

    assert heartbeat.manufacturer() == "Yamaha"


def test_should_return_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    heartbeat = YamahaHeartbeat()

    assert (
        heartbeat.plugin_name()
        == "Yamaha Official Driver Plugin"
    )


def test_should_return_version() -> None:
    """
    Deve retornar a versão do plugin.
    """

    heartbeat = YamahaHeartbeat()

    assert heartbeat.version() == "1.0.0"


def test_should_have_string_representation() -> None:
    """
    Deve possuir representação textual.
    """

    heartbeat = YamahaHeartbeat()

    representation = repr(heartbeat)

    assert "YamahaHeartbeat" in representation
    assert "manufacturer='Yamaha'" in representation
    assert "running=False" in representation

