"""
Testes do ConsoleRepository.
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
from console.console_repository import (
    ConsoleRepository,
)
from console.hardware_profile import (
    HardwareProfile,
)
from console.manufacturer import (
    Manufacturer,
)


def create_console(
    name: str = "Ui24R",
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
        input_channels=24,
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

    capabilities = ConsoleCapabilities(
        supports_snapshot=True,
        supports_scenes=True,
        supports_websocket=True,
        supports_usb_audio=True,
        supports_multitrack=True,
        supports_remote_control=True,
    )

    return Console(
        model=model,
        hardware=hardware,
        capabilities=capabilities,
    )


def test_repository_starts_empty() -> None:
    """
    Deve iniciar vazio.
    """

    repository = ConsoleRepository()

    assert (
        repository.count()
        == 0
    )


def test_add_console() -> None:
    """
    Deve adicionar um
    console.
    """

    repository = ConsoleRepository()

    console = create_console()

    repository.add(
        console,
    )

    assert (
        repository.count()
        == 1
    )


def test_get_all() -> None:
    """
    Deve retornar todos
    os consoles.
    """

    repository = ConsoleRepository()

    first = create_console(
        "Ui24R",
    )

    second = create_console(
        "Ui16",
    )

    repository.add(
        first,
    )

    repository.add(
        second,
    )

    consoles = (
        repository.get_all()
    )

    assert (
        len(
            consoles,
        )
        == 2
    )


def test_get_by_name() -> None:
    """
    Deve localizar um
    console pelo nome.
    """

    repository = ConsoleRepository()

    console = create_console()

    repository.add(
        console,
    )

    result = (
        repository.get_by_name(
            "Ui24R",
        )
    )

    assert (
        result
        == console
    )


def test_get_by_name_not_found() -> None:
    """
    Deve retornar None
    quando não encontrar.
    """

    repository = ConsoleRepository()

    assert (
        repository.get_by_name(
            "X32",
        )
        is None
    )


def test_clear() -> None:
    """
    Deve remover todos
    os consoles.
    """

    repository = ConsoleRepository()

    repository.add(
        create_console(),
    )

    repository.clear()

    assert (
        repository.count()
        == 0
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade de consoles.
    """

    repository = ConsoleRepository()

    repository.add(
        create_console(),
    )

    repository.add(
        create_console(
            "Ui16",
        ),
    )

    assert (
        repository.count()
        == 2
    )


