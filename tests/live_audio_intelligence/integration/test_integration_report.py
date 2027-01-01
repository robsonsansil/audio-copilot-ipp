"""
Testes unitários para integration_report.py

I-105.7 — Final Integration
"""

from datetime import datetime

from src.audio_copilot.live_audio_intelligence.integration.integration_configuration import (
    IntegrationConfiguration,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_report import (
    IntegrationReport,
    IntegrationReportBuilder,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_status import (
    IntegrationStatus,
)
from src.audio_copilot.live_audio_intelligence.integration.module_registry import (
    ModuleRegistry,
)
from src.audio_copilot.live_audio_intelligence.integration.pipeline_validator import (
    Pipeline,
    PipelineValidator,
)


class DummyModule:
    """Módulo fictício utilizado nos testes."""


def create_builder() -> IntegrationReportBuilder:
    """
    Cria um IntegrationReportBuilder válido.
    """

    configuration = IntegrationConfiguration()

    status = IntegrationStatus()
    status.total_modules = 3
    status.validated_modules = 2
    status.failed_modules = 1

    registry = ModuleRegistry()
    registry.register("models", DummyModule())
    registry.register("audio_analysis", DummyModule())
    registry.register("context_engine", DummyModule())

    pipelines = PipelineValidator()
    pipelines.register(
        Pipeline(
            name="main_pipeline",
            stages=(
                "continuous_monitoring",
                "audio_analysis",
                "intent_detection",
            ),
        )
    )

    return IntegrationReportBuilder(
        configuration,
        status,
        registry,
        pipelines,
    )


def test_create_report():
    """
    Deve construir um relatório.
    """

    builder = create_builder()

    report = builder.build()

    assert isinstance(report, IntegrationReport)


def test_generated_at():
    """
    O relatório deve possuir data de geração.
    """

    builder = create_builder()

    report = builder.build()

    assert isinstance(report.generated_at, datetime)


def test_configuration():
    """
    Deve preencher corretamente a configuração.
    """

    builder = create_builder()

    report = builder.build()

    configuration = report.configuration

    assert configuration["total_validations"] == 8
    assert configuration["generate_report"] is True
    assert configuration["stop_on_first_error"] is True
    assert configuration["enabled_modules"] == []
    assert configuration["metadata"] == {}


def test_status():
    """
    Deve copiar corretamente o status.
    """

    builder = create_builder()

    report = builder.build()

    status = report.status

    assert status["total_modules"] == 3
    assert status["validated_modules"] == 2
    assert status["failed_modules"] == 1
    assert status["progress"] == 66.67


def test_modules():
    """
    Deve listar os módulos registrados.
    """

    builder = create_builder()

    report = builder.build()

    assert report.modules == [
        "models",
        "audio_analysis",
        "context_engine",
    ]


def test_pipelines():
    """
    Deve listar os pipelines registrados.
    """

    builder = create_builder()

    report = builder.build()

    assert report.pipelines == [
        "main_pipeline",
    ]


def test_summary():
    """
    Deve preencher corretamente o resumo.
    """

    builder = create_builder()

    report = builder.build()

    summary = report.summary

    assert summary["total_modules"] == 3
    assert summary["total_pipelines"] == 1
    assert summary["validated_modules"] == 2
    assert summary["failed_modules"] == 1
    assert summary["progress"] == 66.67
    assert summary["success"] is False


def test_to_dict():
    """
    Deve converter o relatório para dicionário.
    """

    builder = create_builder()

    report = builder.build()

    data = report.to_dict()

    assert isinstance(data, dict)

    assert "generated_at" in data
    assert "configuration" in data
    assert "status" in data
    assert "modules" in data
    assert "pipelines" in data
    assert "summary" in data


def test_empty_report():
    """
    Deve gerar relatório mesmo sem módulos.
    """

    configuration = IntegrationConfiguration()

    status = IntegrationStatus()

    registry = ModuleRegistry()

    pipelines = PipelineValidator()

    report = IntegrationReportBuilder(
        configuration,
        status,
        registry,
        pipelines,
    ).build()

    assert report.modules == []
    assert report.pipelines == []
    assert report.summary["total_modules"] == 0
    assert report.summary["total_pipelines"] == 0


def test_configuration_metadata():
    """
    Deve incluir os metadados da configuração.
    """

    configuration = IntegrationConfiguration()

    configuration.set_metadata("version", "1.0")
    configuration.set_metadata("author", "Robson")

    builder = IntegrationReportBuilder(
        configuration,
        IntegrationStatus(),
        ModuleRegistry(),
        PipelineValidator(),
    )

    report = builder.build()

    assert report.configuration["metadata"] == {
        "version": "1.0",
        "author": "Robson",
    }


def test_enabled_modules_configuration():
    """
    Deve incluir os módulos habilitados na configuração.
    """

    configuration = IntegrationConfiguration()

    configuration.enable_module("models")
    configuration.enable_module("audio_analysis")

    builder = IntegrationReportBuilder(
        configuration,
        IntegrationStatus(),
        ModuleRegistry(),
        PipelineValidator(),
    )

    report = builder.build()

    assert report.configuration["enabled_modules"] == [
        "models",
        "audio_analysis",
    ]


