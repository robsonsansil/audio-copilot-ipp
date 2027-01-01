"""
Audio Copilot 

Testes do
AudioBusDiscovery.
"""

from discovery.audio_bus_discovery import (
    AudioBusDiscovery,
)


def test_main() -> None:
    """
    Deve armazenar
    barramentos
    Main.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.main.append(
        "Main L/R",
    )

    assert (
        len(
            discovery.main,
        )
        == 1
    )


def test_aux() -> None:
    """
    Deve armazenar
    barramentos
    AUX.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.aux.append(
        "Aux 1",
    )

    assert (
        len(
            discovery.aux,
        )
        == 1
    )


def test_matrix() -> None:
    """
    Deve armazenar
    barramentos
    Matrix.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.matrix.append(
        "Matrix 1",
    )

    assert (
        len(
            discovery.matrix,
        )
        == 1
    )


def test_fx() -> None:
    """
    Deve armazenar
    barramentos
    FX.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.fx.append(
        "FX 1",
    )

    assert (
        len(
            discovery.fx,
        )
        == 1
    )


def test_broadcast() -> None:
    """
    Deve armazenar
    barramentos de
    Broadcast.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.broadcast.append(
        "Broadcast",
    )

    assert (
        len(
            discovery.broadcast,
        )
        == 1
    )


def test_recording() -> None:
    """
    Deve armazenar
    barramentos de
    Recording.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.recording.append(
        "Recording",
    )

    assert (
        len(
            discovery.recording,
        )
        == 1
    )


def test_hardware_outputs() -> None:
    """
    Deve armazenar
    Hardware
    Outputs.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.hardware_outputs.append(
        "Output 1",
    )

    assert (
        len(
            discovery.hardware_outputs,
        )
        == 1
    )


def test_headphones() -> None:
    """
    Deve armazenar
    barramentos de
    Headphones.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.headphones.append(
        "Phones",
    )

    assert (
        len(
            discovery.headphones,
        )
        == 1
    )


def test_total_buses() -> None:
    """
    Deve retornar a
    quantidade total
    de barramentos.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.main.append(
        "Main",
    )

    discovery.aux.append(
        "Aux 1",
    )

    discovery.fx.append(
        "FX 1",
    )

    assert (
        discovery.total_buses()
        == 3
    )


def test_is_empty() -> None:
    """
    Deve informar
    quando não houver
    barramentos.
    """

    discovery = (
        AudioBusDiscovery()
    )

    assert (
        discovery.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar
    quando houver
    barramentos.
    """

    discovery = (
        AudioBusDiscovery()
    )

    discovery.main.append(
        "Main",
    )

    assert (
        discovery.is_empty()
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    discovery = (
        AudioBusDiscovery()
    )

    assert isinstance(
        discovery,
        AudioBusDiscovery,
    )


