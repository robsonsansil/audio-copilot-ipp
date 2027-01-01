"""
Audio Copilot 

Testes do HPF Comparer.
"""

from recommendations.engine import RecommendationEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_hpf_ok():
    """
    O cenário padrão não deve gerar
    recomendações de HPF.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "HPF"
        for item in result.items
    )


def test_missing_hpf():
    """
    Deve recomendar ajustes quando
    o HPF estiver diferente do perfil.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = RecommendationEngine().execute(mixer)

    assert any(
        item.item == "HPF"
        for item in result.items
    )


def test_wrong_eq_does_not_affect_hpf():
    """
    Alterações na Equalização não devem
    gerar recomendações de HPF.
    """

    mixer = ScenarioFactory.wrong_eq()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "HPF"
        for item in result.items
    )


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar
    recomendações de HPF.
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



