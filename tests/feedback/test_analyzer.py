"""
Audio Copilot 

Testes do Feedback Analyzer.
"""

from feedback.analyzer import FeedbackAnalyzer
from feedback.result import FeedbackResult

from tests.fixtures.scenarios import ScenarioFactory


def test_analyzer_returns_feedback_result():
    """
    A análise deve retornar um FeedbackResult.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.church_default()
    )

    assert isinstance(
        result,
        FeedbackResult,
    )


def test_analyzer_default_scenario():
    """
    O cenário padrão deve ser analisado.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.church_default()
    )

    assert result is not None


def test_analyzer_empty_mixer():
    """
    Uma mesa vazia deve ser analisada.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.empty()
    )

    assert result is not None


def test_analyzer_stress_scenario():
    """
    Deve analisar uma mesa com muitos canais.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.stress_test()
    )

    assert result is not None


def test_analyzer_returns_default_risk():
    """
    Na versão inicial o risco deve ser LOW.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.church_default()
    )

    assert result.risk.value == "low"


def test_analyzer_returns_default_severity():
    """
    Na versão inicial a severidade deve ser LOW.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.church_default()
    )

    assert result.severity.value == "low"


def test_analyzer_has_no_frequency():
    """
    Na primeira versão não existe frequência estimada.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.church_default()
    )

    assert result.frequency is None


def test_analyzer_has_no_recommendations():
    """
    Na primeira versão não devem existir recomendações.
    """

    analyzer = FeedbackAnalyzer()

    result = analyzer.analyze(
        ScenarioFactory.church_default()
    )

    assert result.total_recommendations == 0



