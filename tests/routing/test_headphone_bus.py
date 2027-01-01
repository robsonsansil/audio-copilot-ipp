"""
Testes do HeadphoneBus.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.headphone_bus import (
    HeadphoneBus,
)
from routing.send_mode import (
    SendMode,
)


def create_bus() -> HeadphoneBus:
    """
    Cria um barramento
    Headphone para os testes.
    """

    return HeadphoneBus(
        index=1,
        name="Headphones",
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
        == "Headphones"
    )


def test_bus_type() -> None:
    """
    Deve possuir o tipo
    HEADPHONES.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.HEADPHONES
    )


def test_group() -> None:
    """
    Deve pertencer ao grupo
    OUTPUT.
    """

    bus = create_bus()

    assert (
        bus.group
        == AudioBusGroup.OUTPUT
    )


def test_send_mode() -> None:
    """
    Deve utilizar o modo
    POST_FADER.
    """

    bus = create_bus()

    assert (
        bus.send_mode
        == SendMode.FIXED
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


def test_is_headphone() -> None:
    """
    Deve identificar que
    é um HeadphoneBus.
    """

    bus = create_bus()

    assert (
        bus.is_headphone()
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
        == "Headphones (Headphones)"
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

    second = HeadphoneBus(
        index=2,
        name="Phones 2",
    )

    assert (
        first != second
    )



