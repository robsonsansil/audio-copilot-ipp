"""
Testes do AuxBus.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.aux_bus import (
    AuxBus,
)
from routing.send_mode import (
    SendMode,
)


def create_bus() -> AuxBus:
    """
    Cria um barramento AUX
    para os testes.
    """

    return AuxBus(
        index=1,
        name="Aux 1",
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
        == "Aux 1"
    )


def test_bus_type() -> None:
    """
    Deve possuir o tipo AUX.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.AUX
    )


def test_group() -> None:
    """
    Deve pertencer ao grupo
    MONITOR.
    """

    bus = create_bus()

    assert (
        bus.group
        == AudioBusGroup.MONITOR
    )


def test_send_mode() -> None:
    """
    Deve utilizar o modo
    PRE_FADER.
    """

    bus = create_bus()

    assert (
        bus.send_mode
        == SendMode.PRE_FADER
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
    Deve iniciar em modo
    mono.
    """

    bus = create_bus()

    assert (
        bus.stereo
        is False
    )


def test_is_aux() -> None:
    """
    Deve identificar que
    é um AuxBus.
    """

    bus = create_bus()

    assert (
        bus.is_aux()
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
        == "Aux 1 (Aux)"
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

    second = AuxBus(
        index=2,
        name="Aux 2",
    )

    assert (
        first != second
    )


