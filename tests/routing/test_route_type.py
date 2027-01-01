"""
Testes da classe
RouteType.
"""

from routing.route_type import (
    RouteType,
)


def test_channel() -> None:
    """
    Deve possuir o tipo
    CHANNEL.
    """

    assert (
        RouteType.CHANNEL
        == "channel"
    )


def test_player() -> None:
    """
    Deve possuir o tipo
    PLAYER.
    """

    assert (
        RouteType.PLAYER
        == "player"
    )


def test_usb_input() -> None:
    """
    Deve possuir o tipo
    USB_INPUT.
    """

    assert (
        RouteType.USB_INPUT
        == "usb_input"
    )


def test_network_input() -> None:
    """
    Deve possuir o tipo
    NETWORK_INPUT.
    """

    assert (
        RouteType.NETWORK_INPUT
        == "network_input"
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


def test_main_lr() -> None:
    """
    Deve possuir o tipo
    MAIN_LR.
    """

    assert (
        RouteType.MAIN_LR
        == "main_lr"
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


def test_subgroup() -> None:
    """
    Deve possuir o tipo
    SUBGROUP.
    """

    assert (
        RouteType.SUBGROUP
        == "subgroup"
    )


def test_dca() -> None:
    """
    Deve possuir o tipo
    DCA.
    """

    assert (
        RouteType.DCA
        == "dca"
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


def test_insert() -> None:
    """
    Deve possuir o tipo
    INSERT.
    """

    assert (
        RouteType.INSERT
        == "insert"
    )


def test_processor() -> None:
    """
    Deve possuir o tipo
    PROCESSOR.
    """

    assert (
        RouteType.PROCESSOR
        == "processor"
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


def test_usb_output() -> None:
    """
    Deve possuir o tipo
    USB_OUTPUT.
    """

    assert (
        RouteType.USB_OUTPUT
        == "usb_output"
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


def test_monitor() -> None:
    """
    Deve possuir o tipo
    MONITOR.
    """

    assert (
        RouteType.MONITOR
        == "monitor"
    )


def test_speaker() -> None:
    """
    Deve possuir o tipo
    SPEAKER.
    """

    assert (
        RouteType.SPEAKER
        == "speaker"
    )


def test_total_values() -> None:
    """
    Deve possuir a
    quantidade correta
    de tipos.
    """

    values = [
        value
        for key, value in (
            RouteType.__dict__.items()
        )
        if (
            key.isupper()
        )
    ]

    assert (
        len(values)
        == 19
    )


def test_instance() -> None:
    """
    A classe deve ser
    instanciável.
    """

    route_type = (
        RouteType()
    )

    assert (
        route_type
        is not None
    )


