"""
Audio Copilot 

Testes do Gate Comparer.
"""

from recommendations.engine import RecommendationEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_gate_ok():
    """
    O cenário padrão não deve gerar
    recomendações de Gate.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Gate"
        for item in result.items
    )


def test_missing_gate():
    """
    Deve recomendar ajustes quando
    o Gate estiver diferente do
    perfil recomendado.
    """

    mixer = ScenarioFactory.missing_gate()

    result = RecommendationEngine().execute(mixer)

    assert any(
        item.item == "Gate"
        for item in result.items
    )


def test_missing_compressor_does_not_affect_gate():
    """
    Alterações no Compressor não devem
    gerar recomendações de Gate.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Gate"
        for item in result.items
    )


def test_wrong_phantom_does_not_affect_gate():
    """
    Alterações no Phantom Power não devem
    gerar recomendações de Gate.
    """

    mixer = ScenarioFactory.wrong_phantom()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Gate"
        for item in result.items
    )


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar
    recomendações de Gate.
    """

    mixer = ScenarioFactory.empty()

    result = RecommendationEngine().execute(mixer)

    assert len(result.items) == 0


def test_stress_mixer():
    """
    O comparador deve suportar uma
    mesa com muitos canais.
    """

    mixer = ScenarioFactory.stress_test()

    result = RecommendationEngine().execute(mixer)

    assert result is not None



