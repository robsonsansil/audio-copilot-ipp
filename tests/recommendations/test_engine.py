"""
Audio Copilot 

Testes da RecommendationEngine.
"""

from recommendations.engine import RecommendationEngine

from recommendations.result import RecommendationResult

from tests.fixtures.scenarios import ScenarioFactory


def test_engine_returns_result():
    """
    A RecommendationEngine deve retornar
    um RecommendationResult.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert isinstance(
        result,
        RecommendationResult,
    )


def test_result_has_items_attribute():
    """
    O resultado deve possuir a coleção
    de recomendações.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert hasattr(result, "items")


def test_default_scenario_generates_no_recommendations():
    """
    O cenário padrão da igreja não deve
    gerar recomendações.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert len(result.items) == 0


def test_empty_mixer_generates_no_recommendations():
    """
    Uma mesa vazia não deve gerar
    recomendações.
    """

    mixer = ScenarioFactory.empty()

    result = RecommendationEngine().execute(mixer)

    assert len(result.items) == 0


def test_stress_mixer():
    """
    A RecommendationEngine deve conseguir
    processar uma mesa com muitos canais.
    """

    mixer = ScenarioFactory.stress_test()

    result = RecommendationEngine().execute(mixer)

    assert result is not None



