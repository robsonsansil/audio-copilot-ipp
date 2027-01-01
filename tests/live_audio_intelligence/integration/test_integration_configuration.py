"""
Testes unitários para integration_configuration.py

I-105.7 — Final Integration
"""

from src.audio_copilot.live_audio_intelligence.integration.integration_configuration import (
    IntegrationConfiguration,
)


def test_default_configuration():
    """Deve criar a configuração padrão."""

    configuration = IntegrationConfiguration()

    assert configuration.validate_modules is True
    assert configuration.validate_pipelines is True
    assert configuration.validate_api is True
    assert configuration.validate_assistances is True
    assert configuration.validate_context_engine is True
    assert configuration.validate_audio_analysis is True
    assert configuration.validate_intent_detection is True
    assert configuration.validate_models is True

    assert configuration.generate_report is True
    assert configuration.stop_on_first_error is True

    assert configuration.enabled_modules == []
    assert configuration.metadata == {}


def test_total_validations():
    """Deve calcular corretamente o total de validações."""

    configuration = IntegrationConfiguration()

    assert configuration.total_validations == 8


def test_total_validations_after_disabling():
    """Deve recalcular o total após desabilitar validações."""

    configuration = IntegrationConfiguration()

    configuration.validate_api = False
    configuration.validate_models = False

    assert configuration.total_validations == 6


def test_report_enabled():
    """Deve indicar se o relatório está habilitado."""

    configuration = IntegrationConfiguration()

    assert configuration.report_enabled is True

    configuration.generate_report = False

    assert configuration.report_enabled is False


def test_enable_module():
    """Deve habilitar um módulo."""

    configuration = IntegrationConfiguration()

    configuration.enable_module("models")

    assert configuration.enabled_modules == ["models"]


def test_enable_module_only_once():
    """Não deve registrar o mesmo módulo duas vezes."""

    configuration = IntegrationConfiguration()

    configuration.enable_module("models")
    configuration.enable_module("models")

    assert configuration.enabled_modules == ["models"]


def test_disable_module():
    """Deve remover um módulo."""

    configuration = IntegrationConfiguration()

    configuration.enable_module("models")
    configuration.enable_module("audio_analysis")

    configuration.disable_module("models")

    assert configuration.enabled_modules == ["audio_analysis"]


def test_disable_non_existing_module():
    """Remover módulo inexistente não deve gerar erro."""

    configuration = IntegrationConfiguration()

    configuration.disable_module("models")

    assert configuration.enabled_modules == []


def test_is_module_enabled_without_list():
    """Sem lista explícita, todos os módulos estão habilitados."""

    configuration = IntegrationConfiguration()

    assert configuration.is_module_enabled("models") is True
    assert configuration.is_module_enabled("qualquer") is True


def test_is_module_enabled():
    """Deve verificar corretamente módulos habilitados."""

    configuration = IntegrationConfiguration()

    configuration.enable_module("models")
    configuration.enable_module("audio_analysis")

    assert configuration.is_module_enabled("models") is True
    assert configuration.is_module_enabled("audio_analysis") is True
    assert configuration.is_module_enabled("context_engine") is False


def test_set_metadata():
    """Deve adicionar metadados."""

    configuration = IntegrationConfiguration()

    configuration.set_metadata("version", "1.0")

    assert configuration.metadata["version"] == "1.0"


def test_get_metadata():
    """Deve recuperar metadados."""

    configuration = IntegrationConfiguration()

    configuration.set_metadata("author", "Robson")

    assert configuration.get_metadata("author") == "Robson"


def test_get_metadata_default():
    """Deve retornar valor padrão quando a chave não existir."""

    configuration = IntegrationConfiguration()

    assert configuration.get_metadata("unknown") is None
    assert configuration.get_metadata("unknown", "default") == "default"


def test_clear_metadata():
    """Deve limpar todos os metadados."""

    configuration = IntegrationConfiguration()

    configuration.set_metadata("a", "1")
    configuration.set_metadata("b", "2")

    configuration.clear_metadata()

    assert configuration.metadata == {}


def test_reset():
    """Deve restaurar toda a configuração padrão."""

    configuration = IntegrationConfiguration()

    configuration.validate_api = False
    configuration.generate_report = False
    configuration.stop_on_first_error = False

    configuration.enable_module("models")
    configuration.set_metadata("author", "Robson")

    configuration.reset()

    assert configuration.validate_modules is True
    assert configuration.validate_pipelines is True
    assert configuration.validate_api is True
    assert configuration.validate_assistances is True
    assert configuration.validate_context_engine is True
    assert configuration.validate_audio_analysis is True
    assert configuration.validate_intent_detection is True
    assert configuration.validate_models is True

    assert configuration.generate_report is True
    assert configuration.stop_on_first_error is True

    assert configuration.enabled_modules == []
    assert configuration.metadata == {}


def test_reset_total_validations():
    """Após reset todas as validações devem voltar."""

    configuration = IntegrationConfiguration()

    configuration.validate_models = False
    configuration.validate_api = False

    configuration.reset()

    assert configuration.total_validations == 8


