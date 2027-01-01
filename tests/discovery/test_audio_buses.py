"""
Audio Copilot 

Testes do
AudioBuses.
"""

from discovery.audio_buses import (
    AudioBuses,
)


def create_audio_buses() -> (
    AudioBuses
):
    """
    Cria uma estrutura
    utilizada nos
    testes.
    """

    return (
        AudioBuses()
    )


def test_main() -> None:
    """
    Deve possuir a
    lista Main.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.main,
        list,
    )


def test_aux() -> None:
    """
    Deve possuir a
    lista Aux.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.aux,
        list,
    )


def test_matrix() -> None:
    """
    Deve possuir a
    lista Matrix.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.matrix,
        list,
    )


def test_fx() -> None:
    """
    Deve possuir a
    lista FX.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.fx,
        list,
    )


def test_broadcast() -> None:
    """
    Deve possuir a
    lista Broadcast.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.broadcast,
        list,
    )


def test_recording() -> None:
    """
    Deve possuir a
    lista Recording.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.recording,
        list,
    )


def test_hardware_outputs() -> None:
    """
    Deve possuir a
    lista de saídas
    físicas.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.hardware_outputs,
        list,
    )


def test_headphones() -> None:
    """
    Deve possuir a
    lista de
    headphones.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses.headphones,
        list,
    )


def test_total_buses() -> None:
    """
    Deve calcular o
    total de
    barramentos.
    """

    buses = (
        create_audio_buses()
    )

    buses.main.append(
        "Main L/R",
    )

    buses.aux.append(
        "Aux 1",
    )

    buses.fx.append(
        "FX 1",
    )

    assert (
        buses.total_buses()
        == 3
    )


def test_is_empty() -> None:
    """
    Deve informar que
    não existem
    barramentos.
    """

    buses = (
        create_audio_buses()
    )

    assert (
        buses.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar que
    existem
    barramentos.
    """

    buses = (
        create_audio_buses()
    )

    buses.main.append(
        "Main L/R",
    )

    assert (
        buses.is_empty()
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    buses = (
        create_audio_buses()
    )

    assert isinstance(
        buses,
        AudioBuses,
    )


