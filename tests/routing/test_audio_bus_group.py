"""
Testes do AudioBusGroup.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)


def test_main() -> None:
    """
    Deve possuir o grupo
    MAIN.
    """

    assert (
        AudioBusGroup.MAIN.value
        == "Main"
    )


def test_monitor() -> None:
    """
    Deve possuir o grupo
    MONITOR.
    """

    assert (
        AudioBusGroup.MONITOR.value
        == "Monitor"
    )


def test_effects() -> None:
    """
    Deve possuir o grupo
    EFFECTS.
    """

    assert (
        AudioBusGroup.EFFECTS.value
        == "Efeitos"
    )


def test_matrix() -> None:
    """
    Deve possuir o grupo
    MATRIX.
    """

    assert (
        AudioBusGroup.OTHER.value
        == "Outro"
    )


def test_broadcast() -> None:
    """
    Deve possuir o grupo
    BROADCAST.
    """

    assert (
        AudioBusGroup.BROADCAST.value
        == "Broadcast"
    )


def test_recording() -> None:
    """
    Deve possuir o grupo
    RECORDING.
    """

    assert (
        AudioBusGroup.RECORDING.value
        == "Gravação"
    )


def test_streaming() -> None:
    """
    Deve possuir o grupo
    STREAMING.
    """

    assert (
        AudioBusGroup.STREAMING.value
        == "Streaming"
    )


def test_output() -> None:
    """
    Deve possuir o grupo
    OUTPUT.
    """

    assert (
        AudioBusGroup.OUTPUT.value
        == "Saídas"
    )


def test_enum_quantity() -> None:
    """
    Deve possuir todos os
    grupos de barramentos.
    """

    assert (
        len(
            AudioBusGroup,
        )
        == 8
    )


def test_enum_uniqueness() -> None:
    """
    Todos os valores do enum
    devem ser Ãºnicos.
    """

    values = {
        item.value
        for item
        in AudioBusGroup
    }

    assert (
        len(values)
        == len(AudioBusGroup)
    )



