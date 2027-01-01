"""
Audio Copilot 

Testes do Phantom Comparer.
"""

from recommendations.engine import RecommendationEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_phantom_ok():
    """
    O cenário padrão não deve gerar
    recomendações de Phantom Power.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Phantom Power"
        for item in result.items
    )


def test_wrong_phantom():
    """
    Deve recomendar ajustes quando
    o Phantom Power estiver diferente
    do perfil recomendado.
    """

    mixer = ScenarioFactory.wrong_phantom()

    result = RecommendationEngine().execute(mixer)

    assert any(
        item.item == "Phantom Power"
        for item in result.items
    )


def test_missing_hpf_does_not_affect_phantom():
    """
    Alterações no HPF não devem gerar
    recomendações de Phantom Power.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Phantom Power"
        for item in result.items
    )


def test_missing_compressor_does_not_affect_phantom():
    """
    Alterações no Compressor não devem
    gerar recomendações de Phantom Power.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Phantom Power"
        for item in result.items
    )


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar
    recomendações de Phantom Power.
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



