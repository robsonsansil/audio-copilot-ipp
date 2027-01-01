"""
Testes do MainBus.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.main_bus import (
    MainBus,
)
from routing.send_mode import (
    SendMode,
)


def create_bus() -> MainBus:
    """
    Cria um barramento Main
    para os testes.
    """

    return MainBus(
        index=1,
        name="Main LR",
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
    Deve possuir o tipo MAIN.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.MAIN
    )


def test_group() -> None:
    """
    Deve pertencer ao grupo
    MAIN.
    """

    bus = create_bus()

    assert (
        bus.group
        == AudioBusGroup.MAIN
    )


def test_send_mode() -> None:
    """
    Deve utilizar o modo
    POST_FADER.
    """

    bus = create_bus()

    assert (
        bus.send_mode
        == SendMode.POST_FADER
    )


def test_enabled() -> None:
    """
    Deve iniciar habilitado.
    """

    bus = create_bus()

    assert (
        bus.enabled
        is True
    )


def test_mute() -> None:
    """
    Deve iniciar sem mute.
    """

    bus = create_bus()

    assert (
        bus.mute
        is False
    )


def test_stereo() -> None:
    """
    Deve ser estéreo.
    """

    bus = create_bus()

    assert (
        bus.stereo
        is True
    )


def test_is_main() -> None:
    """
    Deve identificar que
    é um MainBus.
    """

    bus = create_bus()

    assert (
        bus.is_main()
        is True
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

    second = MainBus(
        index=2,
        name="Main Mono",
    )

    assert (
        first != second
    )


