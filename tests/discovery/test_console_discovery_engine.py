"""
Audio Copilot 

Testes da
ConsoleDiscoveryEngine.
"""

from discovery.audio_bus_discovery import (
    AudioBusDiscovery,
)

from discovery.console_discovery_engine import (
    ConsoleDiscoveryEngine,
)

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)

from discovery.discovery_report import (
    DiscoveryReport,
)

from discovery.manufacturer_adapter import (
    ManufacturerAdapter,
)

from discovery.manufacturer_registry import (
    ManufacturerRegistry,
)

from processors.processor_repository import (
    ProcessorRepository,
)

from routing.route_repository import (
    RouteRepository,
)


class FakeManufacturerAdapter(
    ManufacturerAdapter,
):
    """
    Adaptador fake
    utilizado nos
    testes.
    """

    def __init__(
        self,
        connected: bool = True,
    ) -> None:

        self._connected = (
            connected
        )

    def connect(
        self,
    ) -> bool:
        """
        Simula a
        conexão com
        o console.
        """

        return (
            self._connected
        )

    def disconnect(
        self,
    ) -> None:
        """
        Simula o
        encerramento
        da conexão.
        """

        self._connected = (
            False
        )

    def is_connected(
        self,
    ) -> bool:
        """
        Informa se o
        console está
        conectado.
        """

        return (
            self._connected
        )

    def discover_info(
        self,
    ) -> ConsoleInfo:
        """
        Simula a
        descoberta das
        informações do
        console.
        """

        return (
            ConsoleInfo(
                manufacturer=(
                    "Soundcraft"
                ),
                model=(
                    "Ui24R"
                ),
                firmware=(
                    "3.4.5"
                ),
            )
        )

    def discover_routes(
        self,
    ) -> RouteRepository:
        """
        Simula a
        descoberta do
        roteamento.
        """

        return (
            RouteRepository()
        )

    def discover_processors(
        self,
    ) -> ProcessorRepository:
        """
        Simula a
        descoberta dos
        processadores.
        """

        return (
            ProcessorRepository()
        )

    def discover_manufacturer_features(
        self,
        model: ConsoleModel,
    ) -> None:
        """
        Simula a
        descoberta dos
        recursos
        específicos do
        fabricante.
        """

        return

    def discover(
        self,
    ) -> ConsoleModel:
        """
        Simula a
        descoberta do
        console.
        """

        model = (
            ConsoleModel()
        )

        model.info = (
            self.discover_info()
        )

        discovery = (
            AudioBusDiscovery()
        )

        discovery.main.append(
            "Main L/R"
        )

        model.audio_buses.main = (
            discovery.main
        )

        model.routes = (
            self.discover_routes()
        )

        model.processors = (
            self.discover_processors()
        )

        self.discover_manufacturer_features(
            model,
        )

        return (
            model
        )

    def manufacturer(
        self,
    ) -> str:

        return (
            "Soundcraft"
        )

    def model(
        self,
    ) -> str:

        return (
            "Ui24R"
        )

    def firmware(
        self,
    ) -> str:

        return (
            "3.4.5"
        )


def create_engine(
    connected: bool = True,
) -> (
    ConsoleDiscoveryEngine
):
    """
    Cria uma engine
    utilizada nos
    testes.
    """

    registry = (
        ManufacturerRegistry()
    )

    registry.register(
        FakeManufacturerAdapter(
            connected,
        ),
    )

    return (
        ConsoleDiscoveryEngine(
            registry,
        )
    )


def test_discover() -> None:
    """
    Deve executar a
    descoberta do
    console.
    """

    engine = (
        create_engine()
    )

    report = (
        engine.discover()
    )

    assert isinstance(
        report,
        DiscoveryReport,
    )


def test_console_model() -> None:
    """
    Deve retornar um
    ConsoleModel.
    """

    engine = (
        create_engine()
    )

    report = (
        engine.discover()
    )

    assert isinstance(
        report.console_model,
        ConsoleModel,
    )


def test_audio_buses() -> None:
    """
    Deve retornar os
    barramentos de
    áudio descobertos.
    """

    engine = (
        create_engine()
    )

    report = (
        engine.discover()
    )

    assert (
        len(
            report.console_model
            .audio_buses
            .main
        )
        == 1
    )

    assert (
        report.console_model
        .audio_buses
        .main[0]
        == "Main L/R"
    )


def test_processors() -> None:
    """
    Deve retornar um
    ProcessorRepository.
    """

    engine = (
        create_engine()
    )

    report = (
        engine.discover()
    )

    assert isinstance(
        report.console_model
        .processors,
        ProcessorRepository,
    )


def test_success() -> None:
    """
    Deve finalizar a
    descoberta com
    sucesso.
    """

    engine = (
        create_engine()
    )

    report = (
        engine.discover()
    )

    assert (
        report.is_success()
        is True
    )


def test_duration() -> None:
    """
    Deve informar a
    duração da
    descoberta.
    """

    engine = (
        create_engine()
    )

    report = (
        engine.discover()
    )

    assert (
        report.duration_ms
        >= 0
    )


def test_no_console_found() -> None:
    """
    Deve informar erro
    quando nenhum
    console estiver
    conectado.
    """

    engine = (
        create_engine(
            False,
        )
    )

    report = (
        engine.discover()
    )

    assert (
        report.is_success()
        is False
    )

    assert (
        report.has_errors()
        is True
    )


def test_registry() -> None:
    """
    Deve armazenar o
    registro de
    fabricantes.
    """

    registry = (
        ManufacturerRegistry()
    )

    engine = (
        ConsoleDiscoveryEngine(
            registry,
        )
    )

    assert (
        engine.registry
        == registry
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    engine = (
        create_engine()
    )

    assert isinstance(
        engine,
        ConsoleDiscoveryEngine,
    )


