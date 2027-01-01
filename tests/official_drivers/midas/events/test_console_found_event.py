"""
Audio Copilot

Official Driver Plugin
Midas

Console found event tests.
"""

from src.official_drivers.midas.events.console_found_event import (
    MidasConsoleFoundEvent,
)


def create_event(
    **kwargs,
) -> MidasConsoleFoundEvent:
    """
    Cria um evento de descoberta de console para testes.
    """

    data = {
        "model": "M32",
        "ip_address": "192.168.0.10",
        "serial_number": "MIDAS123456",
        "firmware": "4.09",
    }

    data.update(kwargs)

    return MidasConsoleFoundEvent(**data)


def test_endpoint() -> None:
    """
    Deve retornar o endereço da console.
    """

    event = create_event()

    assert event.endpoint() == "192.168.0.10"


def test_has_serial_number() -> None:
    """
    Deve indicar que existe número de série.
    """

    event = create_event()

    assert event.has_serial_number() is True


def test_has_no_serial_number() -> None:
    """
    Deve indicar que não existe número de série.
    """

    event = create_event(
        serial_number="",
    )

    assert event.has_serial_number() is False


def test_has_firmware() -> None:
    """
    Deve indicar que existe versão de firmware.
    """

    event = create_event()

    assert event.has_firmware() is True


def test_has_no_firmware() -> None:
    """
    Deve indicar que não existe versão de firmware.
    """

    event = create_event(
        firmware="",
    )

    assert event.has_firmware() is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    event = create_event()

    representation = repr(event)

    assert "MidasConsoleFoundEvent" in representation
    assert "model='M32'" in representation
    assert "ip='192.168.0.10'" in representation
    assert "serial='MIDAS123456'" in representation
