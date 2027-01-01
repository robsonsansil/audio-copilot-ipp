"""
Audio Copilot

Official Driver Plugin
Midas

Parameter changed event tests.
"""

from src.official_drivers.midas.events.parameter_changed_event import (
    MidasParameterChangedEvent,
)


def create_event() -> MidasParameterChangedEvent:
    """
    Cria um evento de alteração de parâmetro para testes.
    """

    return MidasParameterChangedEvent(
        parameter="gain",
        old_value=-10.0,
        new_value=5.0,
        channel="CH01",
    )


def test_has_changed() -> None:
    """
    Deve indicar que o parâmetro foi alterado.
    """

    event = create_event()

    assert event.has_changed() is True


def test_has_not_changed() -> None:
    """
    Deve indicar que o parâmetro não foi alterado.
    """

    event = MidasParameterChangedEvent(
        parameter="gain",
        old_value=5.0,
        new_value=5.0,
    )

    assert event.has_changed() is False


def test_has_channel() -> None:
    """
    Deve indicar que existe um canal associado.
    """

    event = create_event()

    assert event.has_channel() is True


def test_has_no_channel() -> None:
    """
    Deve indicar que não existe um canal associado.
    """

    event = MidasParameterChangedEvent(
        parameter="gain",
        old_value=-10.0,
        new_value=5.0,
    )

    assert event.has_channel() is False


def test_value_pair() -> None:
    """
    Deve retornar o par de valores.
    """

    event = create_event()

    assert event.value_pair() == (
        -10.0,
        5.0,
    )


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    event = create_event()

    representation = repr(event)

    assert "MidasParameterChangedEvent" in representation
    assert "parameter='gain'" in representation
    assert "old_value=-10.0" in representation
    assert "new_value=5.0" in representation
