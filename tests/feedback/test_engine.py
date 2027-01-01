"""
Audio Copilot 

Testes da Feedback Engine.
"""

from feedback.engine import FeedbackEngine

from feedback.result import FeedbackResult

from tests.fixtures.scenarios import ScenarioFactory


def test_engine_returns_feedback_result():
    """
    A execução deve retornar um FeedbackResult.
    """

    engine = FeedbackEngine()

    result = engine.execute(
        ScenarioFactory.church_default()
    )

    assert isinstance(
        result,
        FeedbackResult,
    )


def test_engine_executes_default_scenario():
    """
    O cenário padrão deve ser processado.
    """

    engine = FeedbackEngine()

    result = engine.execute(
        ScenarioFactory.church_default()
    )

    assert result is not None


def test_engine_executes_empty_mixer():
    """
    Uma mesa vazia deve ser processada.
    """

    engine = FeedbackEngine()

    result = engine.execute(
        ScenarioFactory.empty()
    )

    assert result is not None


def test_engine_executes_stress_scenario():
    """
    Deve suportar uma mesa com muitos canais.
    """

    engine = FeedbackEngine()

    result = engine.execute(
        ScenarioFactory.stress_test()
    )

    assert result is not None


def test_engine_has_analyzer():
    """
    O motor deve possuir um analisador.
    """

    engine = FeedbackEngine()

    assert engine.analyzer is not None



