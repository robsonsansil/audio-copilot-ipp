"""
Testes unitários para final_integration.py

I-105.7 — Final Integration
"""

import pytest

from src.audio_copilot.live_audio_intelligence.integration.exceptions import (
    IntegrationNotReadyError,
)
from src.audio_copilot.live_audio_intelligence.integration.final_integration import (
    FinalIntegration,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_configuration import (
    IntegrationConfiguration,
)
from src.audio_copilot.live_audio_intelligence.integration.integration_report import (
    IntegrationReport,
)
from src.audio_copilot.live_audio_intelligence.integration.pipeline_validator import (
    Pipeline,
)


class DummyModule:
    """Módulo fictício utilizado nos testes."""


def create_pipeline() -> Pipeline:
    """
    Cria um pipeline válido.
    """

    return Pipeline(
        name="main_pipeline",
        stages=(
            "continuous_monitoring",
            "audio_analysis",
            "intent_detection",
        ),
    )


def create_integration() -> FinalIntegration:
    """
    Cria uma integração pronta para testes.
    """

    integration = FinalIntegration()

    integration.register_module(
        "models",
        DummyModule(),
    )

    integration.register_module(
        "audio_analysis",
        DummyModule(),
    )

    integration.register_pipeline(
        create_pipeline(),
    )

    return integration


def test_constructor():
    """
    Deve criar corretamente todos os componentes.
    """

    integration = FinalIntegration()

    assert isinstance(
        integration.configuration,
        IntegrationConfiguration,
    )

    assert integration.status is not None
    assert integration.registry is not None
    assert integration.pipeline_validator is not None
    assert integration.validator is not None


def test_constructor_with_configuration():
    """
    Deve aceitar configuração personalizada.
    """

    configuration = IntegrationConfiguration()

    integration = FinalIntegration(configuration)

    assert integration.configuration is configuration


def test_ready_without_modules():
    """
    Não deve estar pronto sem módulos.
    """

    integration = FinalIntegration()

    assert integration.ready is False


def test_ready_without_pipeline():
    """
    Não deve estar pronto sem pipeline.
    """

    integration = FinalIntegration()

    integration.register_module(
        "models",
        DummyModule(),
    )

    assert integration.ready is False


def test_ready():
    """
    Deve ficar pronto quando possuir módulos e pipeline.
    """

    integration = create_integration()

    assert integration.ready is True


def test_register_module():
    """
    Deve registrar módulos.
    """

    integration = FinalIntegration()

    integration.register_module(
        "models",
        DummyModule(),
    )

    assert integration.registry.total_modules == 1


def test_register_pipeline():
    """
    Deve registrar pipelines.
    """

    integration = FinalIntegration()

    integration.register_pipeline(
        create_pipeline(),
    )

    assert integration.pipeline_validator.total_pipelines == 1


def test_validate():
    """
    Deve validar corretamente uma integração pronta.
    """

    integration = create_integration()

    assert integration.validate() is True


def test_execute_without_ready():
    """
    Deve impedir execução quando a integração não estiver pronta.
    """

    integration = FinalIntegration()

    with pytest.raises(IntegrationNotReadyError):
        integration.execute()


def test_execute():
    """
    Deve executar toda a integração.
    """

    integration = create_integration()

    report = integration.execute()

    assert isinstance(
        report,
        IntegrationReport,
    )


def test_execute_updates_status():
    """
    Deve atualizar corretamente o status.
    """

    integration = create_integration()

    integration.execute()

    assert integration.status.is_success is True
    assert integration.status.validated_modules == 2
    assert integration.status.failed_modules == 0


def test_execute_progress():
    """
    O progresso deve atingir 100%.
    """

    integration = create_integration()

    integration.execute()

    assert integration.status.progress == 100.0


def test_execute_generates_report():
    """
    Deve gerar relatório consistente.
    """

    integration = create_integration()

    report = integration.execute()

    assert report.summary["total_modules"] == 2
    assert report.summary["total_pipelines"] == 1
    assert report.summary["validated_modules"] == 2
    assert report.summary["failed_modules"] == 0
    assert report.summary["success"] is True


def test_reset():
    """
    Deve restaurar completamente a integração.
    """

    integration = create_integration()

    integration.execute()

    integration.reset()

    assert integration.ready is False

    assert integration.registry.total_modules == 0
    assert integration.pipeline_validator.total_pipelines == 0

    assert integration.status.total_modules == 0
    assert integration.status.validated_modules == 0
    assert integration.status.failed_modules == 0

    assert integration.status.messages == []


def test_execute_after_reset():
    """
    Deve permitir nova integração após reset.
    """

    integration = create_integration()

    integration.execute()

    integration.reset()

    integration.register_module(
        "models",
        DummyModule(),
    )

    integration.register_pipeline(
        create_pipeline(),
    )

    report = integration.execute()

    assert isinstance(
        report,
        IntegrationReport,
    )


def test_multiple_execute():
    """
    Deve permitir múltiplas execuções consecutivas.
    """

    integration = create_integration()

    report1 = integration.execute()
    report2 = integration.execute()

    assert isinstance(report1, IntegrationReport)
    assert isinstance(report2, IntegrationReport)


def test_register_multiple_modules():
    """
    Deve registrar vários módulos.
    """

    integration = FinalIntegration()

    for i in range(10):
        integration.register_module(
            f"module_{i}",
            DummyModule(),
        )

    integration.register_pipeline(
        create_pipeline(),
    )

    assert integration.ready is True
    assert integration.registry.total_modules == 10


