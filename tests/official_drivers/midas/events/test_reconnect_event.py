"""
Tests for Midas reconnect event.
"""

from src.official_drivers.midas.events.reconnect_event import (
    MidasReconnectEvent,
)


def create_event(
    **kwargs,
) -> MidasReconnectEvent:
    """
    Cria um evento de reconexão para testes.
    """

    data = {
        "endpoint": "192.168.0.10:10023",
        "attempt": 2,
        "max_attempts": 5,
        "success": False,
    }

    data.update(kwargs)

    return MidasReconnectEvent(**data)


def test_has_succeeded() -> None:
    """
    Deve indicar quando a reconexão foi bem-sucedida.
    """

    event = create_event(
        success=True,
    )

    assert event.has_succeeded() is True


def test_has_failed() -> None:
    """
    Deve indicar quando a reconexão falhou.
    """

    event = create_event()

    assert event.has_failed() is True


def test_has_failed_false() -> None:
    """
    Deve indicar quando a reconexão não falhou.
    """

    event = create_event(
        success=True,
    )

    assert event.has_failed() is False


def test_is_last_attempt() -> None:
    """
    Deve indicar quando é a última tentativa.
    """

    event = create_event(
        attempt=5,
        max_attempts=5,
    )

    assert event.is_last_attempt() is True


def test_is_not_last_attempt() -> None:
    """
    Deve indicar quando ainda existem tentativas restantes.
    """

    event = create_event(
        attempt=2,
        max_attempts=5,
    )

    assert event.is_last_attempt() is False


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    event = create_event()

    assert (
        repr(event)
        == (
            "MidasReconnectEvent("
            "endpoint='192.168.0.10:10023', "
            "attempt=2, "
            "success=False)"
        )
    )
