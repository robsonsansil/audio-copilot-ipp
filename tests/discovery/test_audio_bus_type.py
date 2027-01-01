"""
Audio Copilot 

Testes do
AudioBusType.
"""

from discovery.audio_bus_type import (
    AudioBusType,
)


def test_main() -> None:
    """
    Deve possuir o
    tipo Main.
    """

    assert (
        AudioBusType.MAIN
        is not None
    )


def test_aux() -> None:
    """
    Deve possuir o
    tipo AUX.
    """

    assert (
        AudioBusType.AUX
        is not None
    )


def test_matrix() -> None:
    """
    Deve possuir o
    tipo Matrix.
    """

    assert (
        AudioBusType.MATRIX
        is not None
    )


def test_fx() -> None:
    """
    Deve possuir o
    tipo FX.
    """

    assert (
        AudioBusType.FX
        is not None
    )


def test_broadcast() -> None:
    """
    Deve possuir o
    tipo Broadcast.
    """

    assert (
        AudioBusType.BROADCAST
        is not None
    )


def test_recording() -> None:
    """
    Deve possuir o
    tipo Recording.
    """

    assert (
        AudioBusType.RECORDING
        is not None
    )


def test_hardware_output() -> None:
    """
    Deve possuir o
    tipo Hardware
    Output.
    """

    assert (
        AudioBusType.HARDWARE_OUTPUT
        is not None
    )


def test_headphones() -> None:
    """
    Deve possuir o
    tipo Headphones.
    """

    assert (
        AudioBusType.HEADPHONES
        is not None
    )


def test_unique_values() -> None:
    """
    Deve possuir
    valores únicos.
    """

    values = {
        item.value
        for item in (
            AudioBusType
        )
    }

    assert (
        len(
            values,
        )
        == len(
            AudioBusType,
        )
    )


def test_total_types() -> None:
    """
    Deve possuir
    todos os tipos
    esperados.
    """

    assert (
        len(
            AudioBusType,
        )
        == 8
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    assert isinstance(
        AudioBusType.MAIN,
        AudioBusType,
    )


