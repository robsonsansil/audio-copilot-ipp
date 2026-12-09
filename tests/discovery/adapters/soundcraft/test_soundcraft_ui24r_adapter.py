"""
Audio Copilot IPP

Testes do
SoundcraftUi24RAdapter.
"""

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)

from discovery.adapters.soundcraft.soundcraft_ui24r_adapter import (
    SoundcraftUi24RAdapter,
)


def create_adapter() -> (
    SoundcraftUi24RAdapter
):
    """
    Cria um adaptador
    utilizado nos
    testes.
    """

    return (
        SoundcraftUi24RAdapter()
    )


def test_initially_disconnected() -> None:
    """
    Deve iniciar sem
    conexão ativa.
    """

    adapter = (
        create_adapter()
    )

    assert (
        adapter.is_connected()
        is False
    )


def test_connect() -> None:
    """
    Deve estabelecer
    conexão.
    """

    adapter = (
        create_adapter()
    )

    assert (
        adapter.connect()
        is True
    )

    assert (
        adapter.is_connected()
        is True
    )


def test_disconnect() -> None:
    """
    Deve encerrar a
    conexão.
    """

    adapter = (
        create_adapter()
    )

    adapter.connect()

    adapter.disconnect()

    assert (
        adapter.is_connected()
        is False
    )


def test_is_connected() -> None:
    """
    Deve informar que
    existe conexão.
    """

    adapter = (
        create_adapter()
    )

    adapter.connect()

    assert (
        adapter.is_connected()
        is True
    )


def test_manufacturer() -> None:
    """
    Deve retornar o
    fabricante.
    """

    adapter = (
        create_adapter()
    )

    assert (
        adapter.manufacturer()
        == "Soundcraft"
    )


def test_model() -> None:
    """
    Deve retornar o
    modelo.
    """

    adapter = (
        create_adapter()
    )

    assert (
        adapter.model()
        == "Ui24R"
    )


def test_firmware() -> None:
    """
    Deve retornar o
    firmware.
    """

    adapter = (
        create_adapter()
    )

    assert (
        adapter.firmware()
        == "Unknown"
    )


def test_discover_info() -> None:
    """
    Deve retornar um
    ConsoleInfo
    preenchido.
    """

    adapter = (
        create_adapter()
    )

    info = (
        adapter.discover_info()
    )

    assert isinstance(
        info,
        ConsoleInfo,
    )

    assert (
        info.manufacturer
        == "Soundcraft"
    )

    assert (
        info.model
        == "Ui24R"
    )

    assert (
        info.firmware
        == "Unknown"
    )


def test_discover_audio_buses() -> None:
    """
    Deve retornar uma
    lista de
    barramentos.
    """

    adapter = (
        create_adapter()
    )

    buses = (
        adapter._discover_audio_buses()
    )

    assert isinstance(
        buses,
        list,
    )

    assert (
        len(
            buses,
        )
        == 0
    )


def test_discover() -> None:
    """
    Deve retornar um
    ConsoleModel
    preenchido.
    """

    adapter = (
        create_adapter()
    )

    model = (
        adapter.discover()
    )

    assert isinstance(
        model,
        ConsoleModel,
    )

    assert (
        model.info
        is not None
    )

    assert (
        model.info.manufacturer
        == "Soundcraft"
    )

    assert (
        model.info.model
        == "Ui24R"
    )

    assert (
        model.info.firmware
        == "Unknown"
    )

    assert (
        isinstance(
            model.audio_buses,
            list,
        )
    )

    assert (
        len(
            model.audio_buses,
        )
        == 0
    )

    assert (
        adapter.is_connected()
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    adapter = (
        create_adapter()
    )

    assert isinstance(
        adapter,
        SoundcraftUi24RAdapter,
    )