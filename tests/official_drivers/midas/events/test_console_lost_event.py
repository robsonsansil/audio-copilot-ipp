"""
Tests for Midas console lost event.
"""

from src.official_drivers.midas.events.console_lost_event import (
    MidasConsoleLostEvent,
)


def create_event(
    **kwargs,
) -> MidasConsoleLostEvent:
    """
    Cria um evento de console perdida para testes.
    """

    data = {
        "model": "M32",
        "ip_address": "192.168.0.10",
        "serial_number": "MIDAS-123456",
        "reason": "Heartbeat timeout",
    }

    data.update(kwargs)

    return MidasConsoleLostEvent(**data)


def test_endpoint() -> None:
    """
    Deve retornar o endereço IP da console.
    """

    event = create_event()

    assert event.endpoint() == "192.168.0.10"


def test_has_serial_number() -> None:
    """
    Deve indicar que existe número de série.
    """

    event = create_event()

    assert event.has_serial_number() is True


def test_has_serial_number_false() -> None:
    """
    Deve indicar quando não existe número de série.
    """

    event = create_event(
        serial_number="",
    )

    assert event.has_serial_number() is False


def test_has_reason() -> None:
    """
    Deve indicar que existe motivo informado.
    """

    event = create_event()

    assert event.has_reason() is True


def test_has_reason_false() -> None:
    """
    Deve indicar quando não existe motivo informado.
    """

    event = create_event(
        reason="",
    )

    assert event.has_reason() is False


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    event = create_event()

    assert (
        repr(event)
        == (
            "MidasConsoleLostEvent("
            "model='M32', "
            "ip='192.168.0.10', "
            "reason='Heartbeat timeout')"
        )
    )
