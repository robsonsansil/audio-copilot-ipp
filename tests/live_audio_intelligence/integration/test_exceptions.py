"""
Testes unitários para exceptions.py

I-105.7 — Final Integration
"""

import pytest

from src.audio_copilot.live_audio_intelligence.integration.exceptions import (
    ConfigurationError,
    IntegrationError,
    IntegrationNotReadyError,
    IntegrationValidationError,
    ModuleAlreadyRegisteredError,
    ModuleNotRegisteredError,
    PipelineValidationError,
    ReportGenerationError,
)


@pytest.mark.parametrize(
    "exception_class",
    [
        ConfigurationError,
        IntegrationValidationError,
        IntegrationNotReadyError,
        ModuleAlreadyRegisteredError,
        ModuleNotRegisteredError,
        PipelineValidationError,
        ReportGenerationError,
    ],
)
def test_exceptions_inherit_from_integration_error(exception_class):
    """
    Todas as exceções devem herdar de IntegrationError.
    """

    assert issubclass(exception_class, IntegrationError)


@pytest.mark.parametrize(
    "exception_class",
    [
        IntegrationError,
        ConfigurationError,
        IntegrationValidationError,
        IntegrationNotReadyError,
        ModuleAlreadyRegisteredError,
        ModuleNotRegisteredError,
        PipelineValidationError,
        ReportGenerationError,
    ],
)
def test_exception_can_be_instantiated(exception_class):
    """
    Todas as exceções devem poder ser instanciadas.
    """

    exception = exception_class("Erro de teste")

    assert isinstance(exception, Exception)
    assert isinstance(exception, exception_class)
    assert str(exception) == "Erro de teste"


@pytest.mark.parametrize(
    "exception_class",
    [
        ConfigurationError,
        IntegrationValidationError,
        IntegrationNotReadyError,
        ModuleAlreadyRegisteredError,
        ModuleNotRegisteredError,
        PipelineValidationError,
        ReportGenerationError,
    ],
)
def test_exception_is_instance_of_integration_error(exception_class):
    """
    Todas as exceções especializadas devem ser instâncias
    de IntegrationError.
    """

    exception = exception_class()

    assert isinstance(exception, IntegrationError)


def test_raise_configuration_error():
    """
    Deve lançar ConfigurationError.
    """

    with pytest.raises(ConfigurationError):
        raise ConfigurationError("Configuração inválida")


def test_raise_integration_validation_error():
    """
    Deve lançar IntegrationValidationError.
    """

    with pytest.raises(IntegrationValidationError):
        raise IntegrationValidationError("Falha de validação")


def test_raise_integration_not_ready_error():
    """
    Deve lançar IntegrationNotReadyError.
    """

    with pytest.raises(IntegrationNotReadyError):
        raise IntegrationNotReadyError("Integração não pronta")


def test_raise_module_already_registered_error():
    """
    Deve lançar ModuleAlreadyRegisteredError.
    """

    with pytest.raises(ModuleAlreadyRegisteredError):
        raise ModuleAlreadyRegisteredError("Módulo já registrado")


def test_raise_module_not_registered_error():
    """
    Deve lançar ModuleNotRegisteredError.
    """

    with pytest.raises(ModuleNotRegisteredError):
        raise ModuleNotRegisteredError("Módulo não registrado")


def test_raise_pipeline_validation_error():
    """
    Deve lançar PipelineValidationError.
    """

    with pytest.raises(PipelineValidationError):
        raise PipelineValidationError("Pipeline inválido")


def test_raise_report_generation_error():
    """
    Deve lançar ReportGenerationError.
    """

    with pytest.raises(ReportGenerationError):
        raise ReportGenerationError("Erro ao gerar relatório")


