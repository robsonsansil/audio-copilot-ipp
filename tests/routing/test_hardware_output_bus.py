"""
Testes do HardwareOutputBus.
"""

from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.hardware_output_bus import (
    HardwareOutputBus,
)
from routing.send_mode import (
    SendMode,
)


def create_bus() -> HardwareOutputBus:
    """
    Cria um barramento
    Hardware Output para
    os testes.
    """

    return HardwareOutputBus(
        index=1,
        name="Output 1",
    )


def test_index() -> None:
    """
    Deve armazenar o Ã­ndice.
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
        == "Output 1"
    )


def test_bus_type() -> None:
    """
    Deve possuir o tipo
    HARDWARE_OUTPUT.
    """

    bus = create_bus()

    assert (
        bus.bus_type
        == AudioBusType.HARDWARE_OUTPUT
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
    """    bus = create_bus()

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
    estÃ©reo.
    """

    bus = create_bus()

    assert (
        bus.stereo
        is False
    )


def test_is_hardware_output() -> None:
    """
    Deve identificar que
    Ã© um HardwareOutputBus.
    """    bus = create_bus()

    assert (
        bus.is_hardware_output()
        is True
    )


def test_str() -> None:
    """
    Deve retornar uma
    representaÃ§Ã£o textual.
    """

    bus = create_bus()

    assert (
        str(
            bus,
        )
        == "Output 1 (Hardware Output)"
    )


def test_equals() -> None:
    """
    Deve considerar iguais
    barramentos idÃªnticos.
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

    second = HardwareOutputBus(
        index=2,
        name="Output 2",
    )

    assert (
        first != second
    )


