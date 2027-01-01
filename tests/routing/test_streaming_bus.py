"""
Testes do StreamingBus.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.send_mode import (
    SendMode,
)
from routing.streaming_bus import (
    StreamingBus,
)


def create_bus() -> StreamingBus:
    """
    Cria um barramento
    Streaming para os testes.
    """

    return StreamingBus(
        index=1,
        name="Streaming",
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
        == "Streaming"
    )


def test_bus_type() -> None:
    """
    Deve possuir o tipo
    STREAMING.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.STREAMING
    )


def test_group() -> None:
    """
    Deve pertencer ao grupo
    STREAMING.
    """

    bus = create_bus()

    assert (
        bus.group
        == AudioBusGroup.STREAMING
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


def test_is_streaming() -> None:
    """
    Deve identificar que
    é um StreamingBus.
    """

    bus = create_bus()

    assert (
        bus.is_streaming()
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
        == "Streaming (Streaming)"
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

    second = StreamingBus(
        index=2,
        name="Streaming 2",
    )

    assert (
        first != second
    )


