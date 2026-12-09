"""
Audio Copilot IPP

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
    ) -> None:

        pass

    def disconnect(
        self,
    ) -> None:

        pass

    def is_connected(
        self,
    ) -> bool:

        return True

    def discover_info(
        self,
    ) -> ConsoleInfo:

        info = (
            ConsoleInfo()
        )

        info.manufacturer = (
            "Soundcraft"
        )

        info.model = (
            "Ui24R"
        )

        info.firmware = (
            "3.4.5"
        )

        return info

    def discover(
        self,
    ) -> ConsoleModel:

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

    adapter.connect()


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