"""
Testes do AudioBus.
"""

from routing.audio_bus import (
    AudioBus,
)
from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.send_mode import (
    SendMode,
)


def create_bus() -> AudioBus:
    """
    Cria um barramento para
    os testes.
    """

    return AudioBus(
        index=1,
        name="Main LR",
        bus_type=AudioBusType.MAIN,
        group=AudioBusGroup.MAIN,
        send_mode=SendMode.POST_FADER,
        mute=False,
        level=0.0,
        enabled=True,
        stereo=True,
        physical_output="XLR 1-2",
    )


def test_index() -> None:
    """
    Deve armazenar o índice.
    """

    bus = create_bus()

    assert (
        bus.index
        == 1
    )


def test_name() -> None:
    """
    Deve armazenar o nome.
    """

    bus = create_bus()

    assert (
        bus.name
        == "Main LR"
    )


def test_bus_type() -> None:
    """
    Deve armazenar o tipo.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.MAIN
    )


def test_group() -> None:
    """
    Deve armazenar o grupo.
    """

    bus = create_bus()

    assert (
        bus.group
        == AudioBusGroup.MAIN
    )


def test_send_mode() -> None:
    """
    Deve armazenar o modo
    de envio.
    """

    bus = create_bus()

    assert (
        bus.send_mode
        == SendMode.POST_FADER
    )


def test_mute() -> None:
    """
    Deve armazenar o estado
    de mute.
    """

    bus = create_bus()

    assert (
        bus.mute
        is False
    )


def test_level() -> None:
    """
    Deve armazenar o nível.
    """

    bus = create_bus()

    assert (
        bus.level
        == 0.0
    )


def test_enabled() -> None:
    """
    Deve armazenar o estado
    de habilitação.
    """

    bus = create_bus()

    assert (
        bus.enabled
        is True
    )


def test_stereo() -> None:
    """
    Deve armazenar o modo
    estéreo.
    """

    bus = create_bus()

    assert (
        bus.stereo
        is True
    )


def test_physical_output() -> None:
    """
    Deve armazenar a saída
    física.
    """

    bus = create_bus()

    assert (
        bus.physical_output
        == "XLR 1-2"
    )


def test_str() -> None:
    """
    Deve retornar uma
    representação textual.
    """

    bus = create_bus()

    assert (
        str(
            bus,
        )
        == "Main LR (Main)"
    )


def test_equals() -> None:
    """
    Deve considerar iguais
    barramentos idênticos.
    """

    first = create_bus()

    second = create_bus()

    assert (
        first == second
    )


def test_not_equals() -> None:
    """
    Deve considerar
    barramentos diferentes.
    """

    first = create_bus()

    second = AudioBus(
        index=2,
        name="Aux 1",
        bus_type=AudioBusType.AUX,
        group=AudioBusGroup.MONITOR,
        send_mode=SendMode.PRE_FADER,
        mute=False,
        level=0.0,
        enabled=True,
        stereo=False,
        physical_output="Aux Out 1",
    )

    assert (
        first != second
    )





