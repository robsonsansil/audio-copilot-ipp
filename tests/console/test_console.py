"""
Testes do Console.
"""

from console.console import (
    Console,
)
from console.console_capabilities import (
    ConsoleCapabilities,
)
from console.console_family import (
    ConsoleFamily,
)
from console.console_model import (
    ConsoleModel,
)
from console.hardware_profile import (
    HardwareProfile,
)
from console.manufacturer import (
    Manufacturer,
)


def create_console(
    name: str = "Ui24R",
    input_channels: int = 24,
) -> Console:
    """
    Cria um console para
    os testes.
    """

    model = ConsoleModel(
        name=name,
        manufacturer=Manufacturer.SOUNDCRAFT,
        family=ConsoleFamily.UI,
    )

    hardware = HardwareProfile(
        input_channels=input_channels,
        aux_buses=10,
        fx_engines=4,
        fx_returns=4,
        matrix_buses=0,
        dca_groups=0,
        mute_groups=6,
        main_outputs=2,
        monitor_outputs=10,
        headphone_outputs=1,
        usb_inputs=32,
        usb_outputs=32,
        ethernet_ports=1,
        midi_ports=0,
        local_preamps=20,
        digital_inputs=2,
        digital_outputs=2,
        stereo_channels=2,
    )

    capabilities = (
        ConsoleCapabilities(
            supports_snapshot=True,
            supports_scenes=True,
            supports_websocket=True,
            supports_usb_audio=True,
            supports_multitrack=True,
            supports_remote_control=True,
        )
    )

    return Console(
        model=model,
        hardware=hardware,
        capabilities=capabilities,
    )


def test_model() -> None:
    """
    Deve armazenar o modelo
    do console.
    """

    console = create_console()

    assert (
        console.model.name
        == "Ui24R"
    )


def test_hardware() -> None:
    """
    Deve armazenar o perfil
    de hardware.
    """

    console = create_console()

    assert (
        console.hardware.input_channels
        == 24
    )


def test_capabilities() -> None:
    """
    Deve armazenar as
    capacidades.
    """

    console = create_console()

    assert (
        console.capabilities
        .supports_snapshot
        is True
    )


def test_manufacturer() -> None:
    """
    Deve retornar o
    fabricante.
    """

    console = create_console()

    assert (
        console.manufacturer
        == Manufacturer.SOUNDCRAFT
    )


def test_family() -> None:
    """
    Deve retornar a família.
    """

    console = create_console()

    assert (
        console.family
        == ConsoleFamily.UI
    )


def test_name() -> None:
    """
    Deve retornar o nome
    do modelo.
    """

    console = create_console()

    assert (
        console.name
        == "Ui24R"
    )


def test_str() -> None:
    """
    Deve retornar uma
    representação textual.
    """

    console = create_console()

    assert (
        str(
            console,
        )
        == "Ui24R"
    )


def test_equals() -> None:
    """
    Deve considerar iguais
    consoles idênticos.
    """

    first = create_console()

    second = create_console()

    assert (
        first == second
    )


def test_not_equals() -> None:
    """
    Deve considerar diferentes
    consoles distintos.
    """

    first = create_console()

    second = create_console(
        input_channels=16,
    )

    assert (
        first != second
    )


