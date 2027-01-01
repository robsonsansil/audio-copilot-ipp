"""
Tests for Midas heartbeat timeout event.
"""

from src.official_drivers.midas.events.heartbeat_timeout_event import (
    MidasHeartbeatTimeoutEvent,
)


def create_event(
    **kwargs,
) -> MidasHeartbeatTimeoutEvent:
    """
    Cria um evento de timeout para testes.
    """

    data = {
        "endpoint": "192.168.0.10:10023",
        "timeout": 5.0,
        "consecutive_failures": 3,
    }

    data.update(kwargs)

    return MidasHeartbeatTimeoutEvent(**data)


def test_has_failures() -> None:
    """
    Deve indicar que existem falhas consecutivas.
    """

    event = create_event()

    assert event.has_failures() is True


def test_has_failures_false() -> None:
    """
    Deve indicar quando não existem falhas consecutivas.
    """

    event = create_event(
        consecutive_failures=0,
    )

    assert event.has_failures() is False


def test_should_reconnect() -> None:
    """
    Deve indicar que uma reconexão deve ser iniciada.
    """

    event = create_event()

    assert event.should_reconnect() is True


def test_should_not_reconnect() -> None:
    """
    Deve indicar que não deve ocorrer reconexão.
    """

    event = create_event(
        consecutive_failures=0,
    )

    assert event.should_reconnect() is False


def test_timeout_seconds() -> None:
    """
    Deve retornar o tempo de timeout.
    """

    event = create_event(
        timeout=7.5,
    )

    assert event.timeout_seconds() == 7.5


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    event = create_event()

    assert (
        repr(event)
        == (
            "MidasHeartbeatTimeoutEvent("
            "endpoint='192.168.0.10:10023', "
            "timeout=5.0, "
            "failures=3)"
        )
    )
