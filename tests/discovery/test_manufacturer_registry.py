"""
Audio Copilot IPP

Testes do
ManufacturerRegistry.
"""

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)

from discovery.manufacturer_adapter import (
    ManufacturerAdapter,
)

from discovery.manufacturer_registry import (
    ManufacturerRegistry,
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
                manufacturer="Soundcraft",
                model="Ui24R",
                firmware="3.4.5",
            )
        )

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


def test_register() -> None:
    """
    Deve registrar um
    adaptador.
    """

    registry = (
        ManufacturerRegistry()
    )

    adapter = (
        FakeManufacturerAdapter()
    )

    registry.register(
        adapter,
    )

    assert (
        len(
            registry.adapters()
        )
        == 1
    )


def test_adapters() -> None:
    """
    Deve retornar todos
    os adaptadores
    registrados.
    """

    registry = (
        ManufacturerRegistry()
    )

    adapter = (
        FakeManufacturerAdapter()
    )

    registry.register(
        adapter,
    )

    adapters = (
        registry.adapters()
    )

    assert (
        adapter
        in adapters
    )


def test_first() -> None:
    """
    Deve retornar o
    primeiro adaptador
    registrado.
    """

    registry = (
        ManufacturerRegistry()
    )

    adapter = (
        FakeManufacturerAdapter()
    )

    registry.register(
        adapter,
    )

    assert (
        registry.first()
        == adapter
    )


def test_first_empty() -> None:
    """
    Deve retornar None
    quando não houver
    adaptadores.
    """

    registry = (
        ManufacturerRegistry()
    )

    assert (
        registry.first()
        is None
    )


def test_multiple_registers() -> None:
    """
    Deve registrar
    múltiplos
    adaptadores.
    """

    registry = (
        ManufacturerRegistry()
    )

    registry.register(
        FakeManufacturerAdapter(),
    )

    registry.register(
        FakeManufacturerAdapter(),
    )

    assert (
        len(
            registry.adapters()
        )
        == 2
    )


def test_registry_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    registry = (
        ManufacturerRegistry()
    )

    assert isinstance(
        registry,
        ManufacturerRegistry,
    )


def test_empty_registry() -> None:
    """
    Deve iniciar o
    registro vazio.
    """

    registry = (
        ManufacturerRegistry()
    )

    assert (
        registry.adapters()
        == []
    )