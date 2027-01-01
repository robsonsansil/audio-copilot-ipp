"""
Audio Copilot 

Testes do Compressor Comparer.
"""

from recommendations.engine import RecommendationEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_compressor_ok():
    """
    O cenário padrão não deve gerar
    recomendações de Compressor.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Compressor"
        for item in result.items
    )


def test_missing_compressor():
    """
    Deve recomendar ajustes quando
    o Compressor estiver diferente
    do perfil recomendado.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = RecommendationEngine().execute(mixer)

    assert any(
        item.item == "Compressor"
        for item in result.items
    )


def test_wrong_gate_does_not_affect_compressor():
    """
    Alterações no Gate não devem gerar
    recomendações de Compressor.
    """

    mixer = ScenarioFactory.missing_gate()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Compressor"
        for item in result.items
    )


def test_wrong_phantom_does_not_affect_compressor():
    """
    Alterações no Phantom Power não devem
    gerar recomendações de Compressor.
    """

    mixer = ScenarioFactory.wrong_phantom()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Compressor"
        for item in result.items
    )


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar
    recomendações de Compressor.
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



