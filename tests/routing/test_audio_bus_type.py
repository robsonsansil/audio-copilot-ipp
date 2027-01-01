"""
Testes do AudioBusType.
"""

from routing.audio_bus_type import (
    AudioBusType,
)


def test_main() -> None:
    """
    Deve possuir o tipo
    MAIN.
    """

    assert (
        AudioBusType.MAIN.value
        == "Main"
    )


def test_aux() -> None:
    """
    Deve possuir o tipo
    AUX.
    """

    assert (
        AudioBusType.AUX.value
        == "Auxiliar"
    )


def test_matrix() -> None:
    """
    Deve possuir o tipo
    MATRIX.
    """

    assert (
        AudioBusType.MATRIX.value
        == "Matrix"
    )


def test_fx() -> None:
    """
    Deve possuir o tipo
    FX.
    """

    assert (
        AudioBusType.FX.value
        == "FX"
    )


def test_broadcast() -> None:
    """
    Deve possuir o tipo
    BROADCAST.
    """

    assert (
        AudioBusType.BROADCAST.value
        == "Broadcast"
    )


def test_recording() -> None:
    """
    Deve possuir o tipo
    RECORDING.
    """

    assert (
        AudioBusType.RECORDING.value
        == "Gravação"
    )


def test_streaming() -> None:
    """
    Deve possuir o tipo
    STREAMING.
    """

    assert (
        AudioBusType.STREAMING.value
        == "Streaming"
    )


def test_headphones() -> None:
    """
    Deve possuir o tipo
    HEADPHONES.
    """

    assert (
        AudioBusType.HEADPHONES.value
        == "Headphones"
    )


def test_hardware_output() -> None:
    """
    Deve possuir o tipo
    HARDWARE_OUTPUT.
    """

    assert (
        AudioBusType.HARDWARE_OUTPUT.value
        == "Saída Física"
    )


def test_enum_quantity() -> None:
    """
    Deve possuir todos os
    tipos de barramentos.
    """

    assert (
        len(
            AudioBusType,
        )
        == 10
    )


def test_enum_uniqueness() -> None:
    """
    Todos os valores do enum
    devem ser Ãºnicos.
    """

    values = {
        item.value
        for item
        in AudioBusType
    }

    assert (
        len(values)
        == len(AudioBusType)
    )



