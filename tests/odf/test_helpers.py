"""
Testes para os helpers compartilhados do Official Driver Framework.
"""

from official_driver_framework.connection_info import OfficialConnectionInfo
from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.plugin_context import PluginContext
from official_driver_framework.templates.minimal_plugin import (
    MinimalDriverPlugin,
)
from tests.odf.helpers import (
    validate_plugin_contract,
)


class DummyPlugin(MinimalDriverPlugin):
    """Plugin mÃ­nimo utilizado pelos testes."""

    def __init__(self) -> None:
        super().__init__(
            metadata=OfficialDriverMetadata(
                plugin_id="dummy.plugin",
                plugin_name="Dummy Plugin",
                manufacturer="Dummy",
                supported_families=("Dummy Family",),
                supported_models=("Dummy Model",),
            ),
            context=PluginContext.default(),
        )

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


class DummyPluginWithContext(MinimalDriverPlugin):
    """Plugin com contexto explÃ­cito."""

    def __init__(self) -> None:
        super().__init__(
            metadata=OfficialDriverMetadata(
                plugin_id="dummy.context",
                plugin_name="Dummy Context",
                manufacturer="Dummy",
                supported_families=("Family",),
                supported_models=("Model",),
            ),
            context=PluginContext.default(),
        )

    def _do_load(self) -> None:
        pass

    def _do_unload(self) -> None:
        pass


def test_validate_plugin_contract():
    """O helper deve validar um plugin compatÃ­vel."""
    plugin = DummyPlugin()

    validate_plugin_contract(
        plugin,
        expected_template=MinimalDriverPlugin,
    )


def test_validate_plugin_contract_without_template():
    """O template esperado Ã© opcional."""
    plugin = DummyPlugin()

    validate_plugin_contract(plugin)


def test_plugin_is_loaded_and_unloaded():
    """O helper deve preservar o estado final descarregado."""
    plugin = DummyPlugin()

    validate_plugin_contract(plugin)

    assert plugin.loaded is False


def test_plugin_context_exists():
    """O plugin deve possuir contexto vÃ¡lido."""
    plugin = DummyPluginWithContext()

    assert isinstance(plugin.context, PluginContext)


def test_plugin_connection_is_none_for_minimal_plugin():
    """MinimalDriverPlugin não deve possuir conexÃ£o."""
    plugin = DummyPlugin()

    assert plugin.connection is None


def test_connection_info_can_be_instantiated():
    """Sanidade do modelo de conexÃ£o utilizado pelo framework."""
    connection = OfficialConnectionInfo()

    assert connection.host == "127.0.0.1"

