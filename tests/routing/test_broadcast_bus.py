"""
Testes do BroadcastBus.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.broadcast_bus import (
    BroadcastBus,
)
from routing.send_mode import (
    SendMode,
)


def create_bus() -> BroadcastBus:
    """
    Cria um barramento
    Broadcast para os testes.
    """

    return BroadcastBus(
        index=1,
        name="Broadcast",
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
        == "Broadcast"
    )


def test_bus_type() -> None:
    """
    Deve possuir o tipo
    BROADCAST.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.BROADCAST
    )


def test_group() -> None:
    """
    Deve pertencer ao grupo
    BROADCAST.
    """

    bus = create_bus()

    assert (
        bus.group
        == AudioBusGroup.BROADCAST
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
    Deve iniciar em modo
    estéreo.
    """

    bus = create_bus()

    assert (
        bus.stereo
        is True
    )


def test_is_broadcast() -> None:
    """
    Deve identificar que
    é um BroadcastBus.
    """

    bus = create_bus()

    assert (
        bus.is_broadcast()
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
        == "Broadcast (Broadcast)"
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

    second = BroadcastBus(
        index=2,
        name="Broadcast 2",
    )

    assert (
        first != second
    )


