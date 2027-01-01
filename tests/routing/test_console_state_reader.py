"""
Testes do ConsoleStateReader.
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
from routing.audio_bus_repository import (
    AudioBusRepository,
)
from routing.console_state_reader import (
    ConsoleStateReader,
)


def create_console() -> Console:
    """
    Cria um console para
    os testes.
    """

    model = ConsoleModel(
        name="Ui24R",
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


def test_read() -> None:
    """
    Deve retornar um
    AudioBusRepository.
    """

    reader = (
        ConsoleStateReader()
    )

    repository = (
        reader.read(
            create_console(),
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
    )


def test_read_empty_repository() -> None:
    """
    Nesta Sprint deve
    retornar um
    repositório vazio.
    """

    reader = (
        ConsoleStateReader()
    )

    repository = (
        reader.read(
            create_console(),
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_refresh() -> None:
    """
    Deve atualizar a
    leitura do estado
    do console.
    """

    reader = (
        ConsoleStateReader()
    )

    repository = (
        reader.refresh(
            create_console(),
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
    )


def test_supports_live_read() -> None:
    """
    Nesta Sprint ainda
    não existe leitura
    em tempo real.
    """

    reader = (
        ConsoleStateReader()
    )

    assert (
        reader.supports_live_read(
            create_console(),
        )
        is False
    )


def test_supports_snapshot() -> None:
    """
    Deve consultar as
    capacidades do
    console.
    """

    reader = (
        ConsoleStateReader()
    )

    assert (
        reader.supports_snapshot(
            create_console(),
        )
        is True
    )


def test_supports_websocket() -> None:
    """
    Deve consultar o
    suporte a WebSocket.
    """

    reader = (
        ConsoleStateReader()
    )

    assert (
        reader.supports_websocket(
            create_console(),
        )
        is True
    )


def test_supports_remote_control() -> None:
    """
    Deve consultar o
    suporte ao controle
    remoto.
    """

    reader = (
        ConsoleStateReader()
    )

    assert (
        reader.supports_remote_control(
            create_console(),
        )
        is True
    )


def test_multiple_reads() -> None:
    """
    Leituras consecutivas
    devem produzir o mesmo
    resultado.
    """

    reader = (
        ConsoleStateReader()
    )

    first = (
        reader.read(
            create_console(),
        )
    )

    second = (
        reader.read(
            create_console(),
        )
    )

    assert (
        first.count()
        == second.count()
    )


