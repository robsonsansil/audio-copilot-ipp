"""
Audio Copilot 

Testes do
ManufacturerAdapter.
"""

import pytest

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)

from discovery.manufacturer_adapter import (
    ManufacturerAdapter,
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
    Implementação fake
    utilizada nos
    testes.
    """

    def connect(
        self,
    ) -> bool:
        """
        Simula uma
        conexão com
        sucesso.
        """

        return True

    def disconnect(
        self,
    ) -> None:
        """
        Simula o
        encerramento da
        conexão.
        """

        return None

    def is_connected(
        self,
    ) -> bool:
        """
        Informa que o
        console está
        conectado.
        """

        return True

    def discover_info(
        self,
    ) -> ConsoleInfo:
        """
        Simula a leitura
        das informações
        do console.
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

        return (
            ConsoleModel()
        )


def test_connect() -> None:
    """
    Deve conectar ao
    console sem gerar
    erro.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    assert (
        adapter.connect()
        is True
    )


def test_disconnect() -> None:
    """
    Deve desconectar do
    console sem gerar
    erro.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    adapter.disconnect()


def test_is_connected() -> None:
    """
    Deve informar que
    existe conexão.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    assert (
        adapter.is_connected()
        is True
    )


def test_discover_info() -> None:
    """
    Deve retornar um
    ConsoleInfo.
    """

    adapter = (
        FakeManufacturerAdapter()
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
        == "3.4.5"
    )


def test_discover_routes() -> None:
    """
    Deve retornar um
    RouteRepository.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    routes = (
        adapter.discover_routes()
    )

    assert isinstance(
        routes,
        RouteRepository,
    )

    assert (
        routes.is_empty()
        is True
    )


def test_discover_processors() -> None:
    """
    Deve retornar um
    ProcessorRepository.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    processors = (
        adapter.discover_processors()
    )

    assert isinstance(
        processors,
        ProcessorRepository,
    )

    assert (
        processors.is_empty()
        is True
    )


def test_discover_manufacturer_features() -> None:
    """
    Deve permitir a
    descoberta dos
    recursos do
    fabricante.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    model = (
        ConsoleModel()
    )

    adapter.discover_manufacturer_features(
        model,
    )


def test_discover() -> None:
    """
    Deve retornar um
    ConsoleModel.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    model = (
        adapter.discover()
    )

    assert isinstance(
        model,
        ConsoleModel,
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    adapter = (
        FakeManufacturerAdapter()
    )

    assert isinstance(
        adapter,
        ManufacturerAdapter,
    )


def test_cannot_instantiate_abstract_class() -> None:
    """
    Não deve permitir
    instanciar a classe
    abstrata.
    """

    with pytest.raises(
        TypeError,
    ):

        ManufacturerAdapter()


