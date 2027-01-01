"""
Audio Copilot 

Testes do
ConsoleModel.
"""

from discovery.audio_buses import (
    AudioBuses,
)

from discovery.console_capabilities import (
    ConsoleCapabilities,
)

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)

from processors.processor_repository import (
    ProcessorRepository,
)

from routing.route import (
    Route,
)

from routing.route_repository import (
    RouteRepository,
)


def create_console_model() -> (
    ConsoleModel
):
    """
    Cria um modelo
    padrão para os
    testes.
    """

    return (
        ConsoleModel(
            info=ConsoleInfo(
                manufacturer=(
                    "Soundcraft"
                ),
                model=(
                    "Ui24R"
                ),
                firmware=(
                    "3.4.5"
                ),
            ),
            capabilities=(
                ConsoleCapabilities(
                    channels=24,
                    aux_buses=10,
                )
            ),
        )
    )


def test_info() -> None:
    """
    Deve armazenar
    corretamente as
    informações do
    console.
    """

    model = (
        create_console_model()
    )

    assert (
        model.info.model
        == "Ui24R"
    )

    assert (
        model.info.manufacturer
        == "Soundcraft"
    )


def test_capabilities() -> None:
    """
    Deve armazenar
    corretamente as
    capacidades do
    console.
    """

    model = (
        create_console_model()
    )

    assert (
        model.capabilities.channels
        == 24
    )

    assert (
        model.capabilities.aux_buses
        == 10
    )


def test_channels() -> None:
    """
    Deve possuir a
    lista de canais.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model.channels,
        list,
    )


def test_audio_buses() -> None:
    """
    Deve possuir a
    estrutura de
    barramentos de
    áudio.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model.audio_buses,
        AudioBuses,
    )


def test_processors() -> None:
    """
    Deve possuir um
    ProcessorRepository.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model.processors,
        ProcessorRepository,
    )


def test_routes() -> None:
    """
    Deve possuir um
    RouteRepository.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model.routes,
        RouteRepository,
    )


def test_hardware_outputs() -> None:
    """
    Deve possuir a
    lista de saídas
    físicas.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model.hardware_outputs,
        list,
    )


def test_metadata() -> None:
    """
    Deve possuir um
    dicionário de
    metadados.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model.metadata,
        dict,
    )


def test_is_empty() -> None:
    """
    Deve informar
    quando o modelo
    estiver vazio.
    """

    model = (
        ConsoleModel()
    )

    assert (
        model.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar
    quando o modelo
    possuir dados.
    """

    model = (
        create_console_model()
    )

    model.routes.add(
        Route(),
    )

    assert (
        model.is_empty()
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    model = (
        create_console_model()
    )

    assert isinstance(
        model,
        ConsoleModel,
    )


