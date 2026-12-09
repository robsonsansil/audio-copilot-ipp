"""
Audio Copilot IPP

Testes do
RouteType.
"""

from routing.route_type import (
    RouteType,
)


def test_main_lr() -> None:
    """
    Deve possuir o tipo
    MAIN_LR.
    """

    assert (
        RouteType.MAIN_LR
        == "main_lr"
    )


def test_aux() -> None:
    """
    Deve possuir o tipo
    AUX.
    """

    assert (
        RouteType.AUX
        == "aux"
    )


def test_matrix() -> None:
    """
    Deve possuir o tipo
    MATRIX.
    """

    assert (
        RouteType.MATRIX
        == "matrix"
    )


def test_fx() -> None:
    """
    Deve possuir o tipo
    FX.
    """

    assert (
        RouteType.FX
        == "fx"
    )


def test_usb() -> None:
    """
    Deve possuir o tipo
    USB.
    """

    assert (
        RouteType.USB
        == "usb"
    )


def test_broadcast() -> None:
    """
    Deve possuir o tipo
    BROADCAST.
    """

    assert (
        RouteType.BROADCAST
        == "broadcast"
    )


def test_recording() -> None:
    """
    Deve possuir o tipo
    RECORDING.
    """

    assert (
        RouteType.RECORDING
        == "recording"
    )


def test_headphones() -> None:
    """
    Deve possuir o tipo
    HEADPHONES.
    """

    assert (
        RouteType.HEADPHONES
        == "headphones"
    )


def test_hardware_output() -> None:
    """
    Deve possuir o tipo
    HARDWARE_OUTPUT.
    """

    assert (
        RouteType.HARDWARE_OUTPUT
        == "hardware_output"
    )