"""
Testes unitários para module_registry.py

I-105.7 — Final Integration
"""

import pytest

from src.audio_copilot.live_audio_intelligence.integration.exceptions import (
    ModuleAlreadyRegisteredError,
    ModuleNotRegisteredError,
)
from src.audio_copilot.live_audio_intelligence.integration.module_registry import (
    ModuleRegistry,
    RegisteredModule,
)


class DummyModule:
    """Módulo fictício utilizado nos testes."""


def test_default_registry():
    """
    Deve criar um registro vazio.
    """

    registry = ModuleRegistry()

    assert registry.total_modules == 0
    assert registry.modules == ()


def test_register_module():
    """
    Deve registrar um módulo.
    """

    registry = ModuleRegistry()

    instance = DummyModule()

    registry.register(
        "models",
        instance,
    )

    assert registry.total_modules == 1
    assert registry.exists("models") is True


def test_register_duplicate_module():
    """
    Não deve permitir registrar o mesmo módulo duas vezes.
    """

    registry = ModuleRegistry()

    registry.register(
        "models",
        DummyModule(),
    )

    with pytest.raises(ModuleAlreadyRegisteredError):
        registry.register(
            "models",
            DummyModule(),
        )


def test_get_module():
    """
    Deve recuperar um módulo registrado.
    """

    registry = ModuleRegistry()

    instance = DummyModule()

    registry.register(
        "models",
        instance,
    )

    module = registry.get("models")

    assert isinstance(module, RegisteredModule)
    assert module.name == "models"
    assert module.instance is instance
    assert module.enabled is True


def test_get_unknown_module():
    """
    Deve lançar exceção ao recuperar módulo inexistente.
    """

    registry = ModuleRegistry()

    with pytest.raises(ModuleNotRegisteredError):
        registry.get("unknown")


def test_unregister_module():
    """
    Deve remover um módulo.
    """

    registry = ModuleRegistry()

    registry.register(
        "models",
        DummyModule(),
    )

    registry.unregister("models")

    assert registry.total_modules == 0
    assert registry.exists("models") is False


def test_unregister_unknown_module():
    """
    Deve lançar exceção ao remover módulo inexistente.
    """

    registry = ModuleRegistry()

    with pytest.raises(ModuleNotRegisteredError):
        registry.unregister("unknown")


def test_enable_module():
    """
    Deve habilitar um módulo.
    """

    registry = ModuleRegistry()

    registry.register(
        "models",
        DummyModule(),
    )

    registry.disable("models")

    assert registry.is_enabled("models") is False

    registry.enable("models")

    assert registry.is_enabled("models") is True


def test_disable_module():
    """
    Deve desabilitar um módulo.
    """

    registry = ModuleRegistry()

    registry.register(
        "models",
        DummyModule(),
    )

    registry.disable("models")

    assert registry.is_enabled("models") is False


def test_enable_unknown_module():
    """
    Deve lançar exceção ao habilitar módulo inexistente.
    """

    registry = ModuleRegistry()

    with pytest.raises(ModuleNotRegisteredError):
        registry.enable("unknown")


def test_disable_unknown_module():
    """
    Deve lançar exceção ao desabilitar módulo inexistente.
    """

    registry = ModuleRegistry()

    with pytest.raises(ModuleNotRegisteredError):
        registry.disable("unknown")


def test_is_enabled_unknown_module():
    """
    Deve lançar exceção ao consultar módulo inexistente.
    """

    registry = ModuleRegistry()

    with pytest.raises(ModuleNotRegisteredError):
        registry.is_enabled("unknown")


def test_clear_registry():
    """
    Deve remover todos os módulos.
    """

    registry = ModuleRegistry()

    registry.register("models", DummyModule())
    registry.register("analysis", DummyModule())
    registry.register("context", DummyModule())

    registry.clear()

    assert registry.total_modules == 0
    assert registry.modules == ()


def test_list_names():
    """
    Deve listar os nomes registrados.
    """

    registry = ModuleRegistry()

    registry.register("models", DummyModule())
    registry.register("analysis", DummyModule())
    registry.register("context", DummyModule())

    names = registry.list_names()

    assert names == (
        "models",
        "analysis",
        "context",
    )


def test_enabled_modules():
    """
    Deve retornar somente módulos habilitados.
    """

    registry = ModuleRegistry()

    registry.register("models", DummyModule())
    registry.register("analysis", DummyModule())
    registry.register("context", DummyModule())

    registry.disable("analysis")

    enabled = registry.enabled_modules()

    assert len(enabled) == 2

    assert enabled[0].name == "models"
    assert enabled[1].name == "context"


def test_disabled_modules():
    """
    Deve retornar somente módulos desabilitados.
    """

    registry = ModuleRegistry()

    registry.register("models", DummyModule())
    registry.register("analysis", DummyModule())
    registry.register("context", DummyModule())

    registry.disable("analysis")

    disabled = registry.disabled_modules()

    assert len(disabled) == 1
    assert disabled[0].name == "analysis"


def test_registered_module_dataclass():
    """
    Deve criar corretamente um RegisteredModule.
    """

    instance = DummyModule()

    module = RegisteredModule(
        name="models",
        instance=instance,
    )

    assert module.name == "models"
    assert module.instance is instance
    assert module.enabled is True


def test_registered_module_disabled():
    """
    Deve permitir criar módulo inicialmente desabilitado.
    """

    instance = DummyModule()

    module = RegisteredModule(
        name="analysis",
        instance=instance,
        enabled=False,
    )

    assert module.enabled is False


