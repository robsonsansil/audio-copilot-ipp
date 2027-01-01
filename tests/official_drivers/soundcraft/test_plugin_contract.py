"""
Tests for Soundcraft Plugin Contract.
"""

from src.official_drivers.soundcraft.constants import (
    PORT,
    PROTOCOL,
)
from src.official_drivers.soundcraft.metadata import SOUNDCRAFT_METADATA
from src.official_drivers.soundcraft.plugin_contract import (
    SoundcraftPlugin,
)


def test_plugin_contract() -> None:
    """
    Verifica se o plugin utiliza o metadata oficial.
    """
    plugin = SoundcraftPlugin()

    assert plugin.metadata is SOUNDCRAFT_METADATA
    assert plugin.plugin_id == SOUNDCRAFT_METADATA.plugin_id
    assert plugin.plugin_name == SOUNDCRAFT_METADATA.plugin_name
    assert plugin.manufacturer == SOUNDCRAFT_METADATA.manufacturer
    assert plugin.version == SOUNDCRAFT_METADATA.version
    assert plugin.framework_version == SOUNDCRAFT_METADATA.framework_version
    assert plugin.contract_version == SOUNDCRAFT_METADATA.contract_version
    assert plugin.supported_families == SOUNDCRAFT_METADATA.supported_families
    assert plugin.supported_models == SOUNDCRAFT_METADATA.supported_models


def test_default_connection() -> None:
    """
    Verifica as configurações padrão de conexão.
    """
    plugin = SoundcraftPlugin()

    assert plugin.host == "127.0.0.1"
    assert plugin.port == PORT
    assert plugin.protocol == PROTOCOL


def test_repr() -> None:
    """
    Verifica a representação textual do plugin.
    """
    plugin = SoundcraftPlugin()

    representation = repr(plugin)

    assert "SoundcraftPlugin" in representation
    assert plugin.manufacturer in representation
    assert plugin.plugin_name in representation
    assert plugin.host in representation
    assert str(plugin.port) in representation
    assert plugin.protocol in representation
    assert plugin.version in representation

