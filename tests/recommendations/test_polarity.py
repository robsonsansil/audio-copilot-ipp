"""
Audio Copilot 

Testes do Polarity Comparer.
"""

from recommendations.engine import RecommendationEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_polarity_ok():
    """
    O cenário padrão não deve gerar
    recomendações de Polaridade.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Polaridade"
        for item in result.items
    )


def test_wrong_polarity():
    """
    Deve recomendar ajustes quando
    a polaridade estiver diferente
    do perfil recomendado.
    """

    mixer = ScenarioFactory.wrong_polarity()

    result = RecommendationEngine().execute(mixer)

    assert any(
        item.item == "Polaridade"
        for item in result.items
    )


def test_missing_hpf_does_not_affect_polarity():
    """
    Alterações no HPF não devem gerar
    recomendações de Polaridade.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Polaridade"
        for item in result.items
    )


def test_wrong_phantom_does_not_affect_polarity():
    """
    Alterações no Phantom Power não devem
    gerar recomendações de Polaridade.
    """

    mixer = ScenarioFactory.wrong_phantom()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Polaridade"
        for item in result.items
    )


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar
    recomendações de Polaridade.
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



