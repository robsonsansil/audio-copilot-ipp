"""
Tests for Behringer plugin contract.
"""

from src.official_drivers.behringer.metadata import (
    BEHRINGER_METADATA,
)
from src.official_drivers.behringer.plugin_contract import (
    BehringerPlugin,
)


def test_plugin_contract() -> None:
    """
    Verifica se o plugin utiliza o metadata oficial.
    """
    plugin = BehringerPlugin()

    assert plugin.metadata is BEHRINGER_METADATA
    assert plugin.plugin_id == "behringer"
    assert (
        plugin.plugin_name
        == "Behringer Official Driver Plugin"
    )
    assert plugin.manufacturer == "Behringer"
    assert plugin.version == "1.0.0"


def test_default_connection() -> None:
    """
    Verifica as configurações padrão de conexão.
    """
    plugin = BehringerPlugin()

    assert plugin.host == "127.0.0.1"
    assert plugin.port is None
    assert plugin.protocol == "TCP"


def test_repr() -> None:
    """
    Verifica a representação textual do plugin.
    """
    plugin = BehringerPlugin()

    representation = repr(plugin)

    assert "BehringerPlugin" in representation
    assert "Behringer" in representation
    assert "Behringer Official Driver Plugin" in representation
    assert "127.0.0.1" in representation
    assert "TCP" in representation
    assert "1.0.0" in representation

