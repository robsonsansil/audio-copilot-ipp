"""
Tests for Allen & Heath discovery protocol.
"""

from src.official_drivers.allen_heath.discovery.discovery_protocol import (
    AllenHeathDiscoveryProtocol,
)
from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)


def test_default_values() -> None:
    """
    Deve criar o protocolo com os valores padrão.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.metadata is ALLEN_HEATH_METADATA

    assert (
        protocol.protocol_name
        == "Allen & Heath Discovery"
    )
    assert protocol.version == "1.0"


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante corretamente.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.manufacturer == "Allen & Heath"


def test_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert (
        protocol.plugin_name
        == "Allen & Heath Official Driver Plugin"
    )


def test_plugin_version() -> None:
    """
    Deve retornar a versão do plugin.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert (
        protocol.plugin_version
        == ALLEN_HEATH_METADATA.version
    )


def test_supported_families() -> None:
    """
    Deve retornar as famílias suportadas.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert (
        protocol.supported_families
        == ALLEN_HEATH_METADATA.supported_families
    )


def test_supported_models() -> None:
    """
    Deve retornar os modelos suportados.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert (
        protocol.supported_models
        == ALLEN_HEATH_METADATA.supported_models
    )


def test_protocol() -> None:
    """
    Deve retornar o nome do protocolo.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert (
        protocol.protocol
        == "Allen & Heath Discovery"
    )


def test_protocol_version() -> None:
    """
    Deve retornar a versão do protocolo.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.protocol_version == "1.0"


def test_supports_broadcast() -> None:
    """
    Deve suportar broadcast.
    """

    protocol = AllenHeathDiscoveryProtocol()

    assert protocol.supports_broadcast is True


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    protocol = AllenHeathDiscoveryProtocol()

    representation = repr(protocol)

    assert (
        "AllenHeathDiscoveryProtocol"
        in representation
    )
    assert (
        "Allen & Heath Discovery"
        in representation
    )
    assert "1.0" in representation

