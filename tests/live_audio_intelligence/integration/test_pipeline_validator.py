"""
Testes unitários para pipeline_validator.py

I-105.7 — Final Integration
"""

import pytest

from src.audio_copilot.live_audio_intelligence.integration.exceptions import (
    ModuleNotRegisteredError,
    PipelineValidationError,
)
from src.audio_copilot.live_audio_intelligence.integration.pipeline_validator import (
    Pipeline,
    PipelineValidator,
)


def create_pipeline(
    name: str = "main_pipeline",
    stages: tuple[str, ...] = (
        "continuous_monitoring",
        "audio_analysis",
        "intent_detection",
    ),
) -> Pipeline:
    """
    Cria um pipeline válido.
    """
    return Pipeline(
        name=name,
        stages=stages,
    )


def test_default_validator():
    """
    Deve criar um validator vazio.
    """

    validator = PipelineValidator()

    assert validator.total_pipelines == 0
    assert validator.pipelines == ()


def test_register_pipeline():
    """
    Deve registrar um pipeline.
    """

    validator = PipelineValidator()

    pipeline = create_pipeline()

    validator.register(pipeline)

    assert validator.total_pipelines == 1
    assert validator.exists("main_pipeline") is True


def test_register_multiple_pipelines():
    """
    Deve registrar vários pipelines.
    """

    validator = PipelineValidator()

    validator.register(create_pipeline("pipeline_1"))
    validator.register(create_pipeline("pipeline_2"))
    validator.register(create_pipeline("pipeline_3"))

    assert validator.total_pipelines == 3


def test_exists():
    """
    Deve verificar existência.
    """

    validator = PipelineValidator()

    validator.register(create_pipeline())

    assert validator.exists("main_pipeline") is True
    assert validator.exists("unknown") is False


def test_get_pipeline():
    """
    Deve recuperar um pipeline.
    """

    validator = PipelineValidator()

    pipeline = create_pipeline()

    validator.register(pipeline)

    recovered = validator.get("main_pipeline")

    assert recovered is pipeline


def test_get_unknown_pipeline():
    """
    Deve lançar exceção quando o pipeline não existir.
    """

    validator = PipelineValidator()

    with pytest.raises(ModuleNotRegisteredError):
        validator.get("unknown")


def test_unregister_pipeline():
    """
    Deve remover um pipeline.
    """

    validator = PipelineValidator()

    validator.register(create_pipeline())

    validator.unregister("main_pipeline")

    assert validator.total_pipelines == 0
    assert validator.exists("main_pipeline") is False


def test_unregister_unknown_pipeline():
    """
    Deve lançar exceção ao remover pipeline inexistente.
    """

    validator = PipelineValidator()

    with pytest.raises(ModuleNotRegisteredError):
        validator.unregister("unknown")


def test_clear():
    """
    Deve remover todos os pipelines.
    """

    validator = PipelineValidator()

    validator.register(create_pipeline("a"))
    validator.register(create_pipeline("b"))
    validator.register(create_pipeline("c"))

    validator.clear()

    assert validator.total_pipelines == 0
    assert validator.pipelines == ()


def test_validate():
    """
    Deve validar pipelines corretos.
    """

    validator = PipelineValidator()

    validator.register(create_pipeline())

    assert validator.validate() is True


def test_validate_without_pipelines():
    """
    Deve falhar sem pipelines.
    """

    validator = PipelineValidator()

    with pytest.raises(PipelineValidationError):
        validator.validate()


def test_validate_empty_pipeline():
    """
    Deve falhar quando um pipeline não possui etapas.
    """

    validator = PipelineValidator()

    validator.register(
        Pipeline(
            name="empty",
            stages=(),
        )
    )

    with pytest.raises(PipelineValidationError):
        validator.validate()


def test_validate_invalid_stage_type():
    """
    Deve falhar quando uma etapa não é string.
    """

    validator = PipelineValidator()

    validator.register(
        Pipeline(
            name="invalid",
            stages=("audio_analysis", 123),
        )
    )

    with pytest.raises(PipelineValidationError):
        validator.validate()


def test_validate_blank_stage():
    """
    Deve falhar quando existir etapa vazia.
    """

    validator = PipelineValidator()

    validator.register(
        Pipeline(
            name="invalid",
            stages=("audio_analysis", ""),
        )
    )

    with pytest.raises(PipelineValidationError):
        validator.validate()


def test_validate_blank_stage_with_spaces():
    """
    Deve falhar quando existir etapa apenas com espaços.
    """

    validator = PipelineValidator()

    validator.register(
        Pipeline(
            name="invalid",
            stages=("audio_analysis", "   "),
        )
    )

    with pytest.raises(PipelineValidationError):
        validator.validate()


def test_register_same_name_overwrites_pipeline():
    """
    Registrar novamente o mesmo nome deve substituir
    o pipeline anterior.
    """

    validator = PipelineValidator()

    validator.register(create_pipeline("pipeline"))

    validator.register(
        Pipeline(
            name="pipeline",
            stages=("context_engine",),
        )
    )

    pipeline = validator.get("pipeline")

    assert validator.total_pipelines == 1
    assert pipeline.stages == ("context_engine",)


def test_pipeline_is_frozen():
    """
    Pipeline deve ser imutável.
    """

    pipeline = create_pipeline()

    with pytest.raises(AttributeError):
        pipeline.name = "novo"


def test_pipeline_properties():
    """
    Deve armazenar corretamente os dados.
    """

    pipeline = Pipeline(
        name="live",
        stages=(
            "audio_analysis",
            "context_engine",
            "decision_engine",
        ),
    )

    assert pipeline.name == "live"

    assert pipeline.stages == (
        "audio_analysis",
        "context_engine",
        "decision_engine",
    )


