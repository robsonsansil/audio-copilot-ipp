"""
Audio Copilot

Official Driver Plugin
Midas

Connection event tests.
"""

from src.official_drivers.midas.events.connection_event import (
    MidasConnectionEvent,
)


def create_event(
    **kwargs,
) -> MidasConnectionEvent:
    """
    Cria um evento de conexão para testes.
    """

    data = {
        "event_type": "connected",
        "endpoint": "192.168.0.10:10023",
        "connected": True,
        "description": "Connection established",
    }

    data.update(kwargs)

    return MidasConnectionEvent(**data)


def test_is_connected() -> None:
    """
    Deve indicar que o evento representa uma conexão.
    """

    event = create_event()

    assert event.is_connected() is True


def test_is_disconnected() -> None:
    """
    Deve indicar que o evento representa uma desconexão.
    """

    event = create_event(
        connected=False,
    )

    assert event.is_disconnected() is True


def test_has_description() -> None:
    """
    Deve indicar que existe uma descrição.
    """

    event = create_event()

    assert event.has_description() is True


def test_has_no_description() -> None:
    """
    Deve indicar que não existe descrição.
    """

    event = create_event(
        description="",
    )

    assert event.has_description() is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    event = create_event()

    assert (
        repr(event)
        == (
            "MidasConnectionEvent("
            "event_type='connected', "
            "endpoint='192.168.0.10:10023', "
            "connected=True)"
        )
    )
