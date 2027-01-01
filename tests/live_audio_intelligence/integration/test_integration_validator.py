"""
Testes unitários para integration_validator.py

I-105.7 — Final Integration
"""

import pytest

from src.audio_copilot.live_audio_intelligence.integration.exceptions import (
    ConfigurationError,
    IntegrationValidationError,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_configuration import (
    IntegrationConfiguration,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_status import (
    IntegrationStatus,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_validator import (
    IntegrationValidator,
)


def create_validator() -> IntegrationValidator:
    """
    Cria um IntegrationValidator válido.
    """

    configuration = IntegrationConfiguration()
    status = IntegrationStatus()

    return IntegrationValidator(configuration, status)


def test_constructor():
    """
    Deve criar corretamente o IntegrationValidator.
    """

    validator = create_validator()

    assert validator.configuration is not None
    assert validator.status is not None


def test_properties():
    """
    Deve expor corretamente suas propriedades.
    """

    validator = create_validator()

    assert isinstance(
        validator.configuration,
        IntegrationConfiguration,
    )

    assert isinstance(
        validator.status,
        IntegrationStatus,
    )


def test_validate():
    """
    Deve validar uma configuração padrão.
    """

    validator = create_validator()

    assert validator.validate() is True


def test_validate_without_validations():
    """
    Deve falhar quando nenhuma validação estiver habilitada.
    """

    configuration = IntegrationConfiguration()

    configuration.validate_modules = False
    configuration.validate_pipelines = False
    configuration.validate_api = False
    configuration.validate_assistances = False
    configuration.validate_context_engine = False
    configuration.validate_audio_analysis = False
    configuration.validate_intent_detection = False
    configuration.validate_models = False

    validator = IntegrationValidator(
        configuration,
        IntegrationStatus(),
    )

    with pytest.raises(IntegrationValidationError):
        validator.validate()


def test_invalid_enabled_modules():
    """
    enabled_modules deve ser uma lista.
    """

    configuration = IntegrationConfiguration()

    configuration.enabled_modules = "models"

    validator = IntegrationValidator(
        configuration,
        IntegrationStatus(),
    )

    with pytest.raises(ConfigurationError):
        validator.validate()


def test_invalid_metadata():
    """
    metadata deve ser um dicionário.
    """

    configuration = IntegrationConfiguration()

    configuration.metadata = []

    validator = IntegrationValidator(
        configuration,
        IntegrationStatus(),
    )

    with pytest.raises(ConfigurationError):
        validator.validate()


def test_validate_after_enabling_module():
    """
    Deve continuar válido após habilitar módulos.
    """

    configuration = IntegrationConfiguration()

    configuration.enable_module("models")
    configuration.enable_module("audio_analysis")

    validator = IntegrationValidator(
        configuration,
        IntegrationStatus(),
    )

    assert validator.validate() is True


def test_validate_with_metadata():
    """
    Deve aceitar metadados.
    """

    configuration = IntegrationConfiguration()

    configuration.set_metadata(
        "version",
        "1.0",
    )

    validator = IntegrationValidator(
        configuration,
        IntegrationStatus(),
    )

    assert validator.validate() is True


def test_validate_after_reset():
    """
    Deve permanecer válido após reset.
    """

    configuration = IntegrationConfiguration()

    configuration.validate_api = False
    configuration.enable_module("models")
    configuration.set_metadata("author", "Robson")

    configuration.reset()

    validator = IntegrationValidator(
        configuration,
        IntegrationStatus(),
    )

    assert validator.validate() is True


def test_multiple_validations():
    """
    Chamadas consecutivas devem permanecer válidas.
    """

    validator = create_validator()

    assert validator.validate() is True
    assert validator.validate() is True
    assert validator.validate() is True


