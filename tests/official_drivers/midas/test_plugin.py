"""
Tests for Midas Official Driver Plugin.
"""

from src.official_drivers.midas.metadata import (
    MIDAS_METADATA,
)
from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


def test_plugin_instance() -> None:
    """Plugin deve ser instanciado corretamente."""

    plugin = MidasPlugin()

    assert isinstance(plugin, MidasPlugin)


def test_metadata() -> None:
    """Valida o objeto de metadata."""

    plugin = MidasPlugin()

    assert plugin.metadata is MIDAS_METADATA


def test_plugin_id() -> None:
    """Valida o identificador do plugin."""

    plugin = MidasPlugin()

    assert plugin.plugin_id == "midas"


def test_plugin_name() -> None:
    """Valida o nome do plugin."""

    plugin = MidasPlugin()

    assert plugin.plugin_name == (
        "Midas Official Driver Plugin"
    )


def test_manufacturer() -> None:
    """Valida o fabricante."""

    plugin = MidasPlugin()

    assert plugin.manufacturer == "Midas"


def test_version() -> None:
    """Valida a versão."""

    plugin = MidasPlugin()

    assert plugin.version == "1.0.0"


def test_framework_version() -> None:
    """Valida a versão do framework."""

    plugin = MidasPlugin()

    assert plugin.framework_version == "1.0.0"


def test_contract_version() -> None:
    """Valida a versão do contrato."""

    plugin = MidasPlugin()

    assert plugin.contract_version == 1


def test_supported_families() -> None:
    """Valida as famílias suportadas."""

    plugin = MidasPlugin()

    assert plugin.supported_families == (
        "M32",
        "Heritage",
    )


def test_supported_models() -> None:
    """Valida os modelos suportados."""

    plugin = MidasPlugin()

    expected = (
        "M32",
        "M32R",
        "M32C",
        "Heritage-D",
        "Heritage 3000",
    )

    assert plugin.supported_models == expected


def test_enabled() -> None:
    """Plugin deve iniciar habilitado."""

    plugin = MidasPlugin()

    assert plugin.enabled is True


def test_official() -> None:
    """Plugin deve ser oficial."""

    plugin = MidasPlugin()

    assert plugin.official is True


def test_initial_state() -> None:
    """Plugin deve iniciar descarregado e parado."""

    plugin = MidasPlugin()

    assert plugin.is_loaded is False
    assert plugin.is_started is False


def test_load() -> None:
    """Deve carregar o plugin."""

    plugin = MidasPlugin()

    plugin.load()

    assert plugin.is_loaded is True
    assert plugin.loaded is True


def test_start() -> None:
    """Deve iniciar um plugin carregado."""

    plugin = MidasPlugin()

    plugin.load()
    plugin.start()

    assert plugin.is_started is True
    assert plugin.started is True


def test_stop() -> None:
    """Deve interromper o plugin."""

    plugin = MidasPlugin()

    plugin.load()
    plugin.start()
    plugin.stop()

    assert plugin.is_started is False
    assert plugin.started is False


def test_unload() -> None:
    """Deve descarregar o plugin."""

    plugin = MidasPlugin()

    plugin.load()
    plugin.start()
    plugin.unload()

    assert plugin.is_loaded is False
    assert plugin.is_started is False
    assert plugin.loaded is False
    assert plugin.started is False


def test_initialize() -> None:
    """initialize() deve carregar o plugin."""

    plugin = MidasPlugin()

    assert plugin.initialize() is None
    assert plugin.is_loaded is True


def test_shutdown() -> None:
    """shutdown() deve parar e descarregar o plugin."""

    plugin = MidasPlugin()

    plugin.initialize()
    plugin.start()

    assert plugin.shutdown() is None

    assert plugin.is_loaded is False
    assert plugin.is_started is False


def test_repr() -> None:
    """Valida a representação textual."""

    plugin = MidasPlugin()

    representation = repr(plugin)

    assert "MidasPlugin" in representation
    assert "plugin_id='midas'" in representation
    assert "version='1.0.0'" in representation
    assert "loaded=False" in representation
    assert "started=False" in representation
