"""
Audio Copilot 

Testes do Equalizer Comparer.
"""

from recommendations.engine import RecommendationEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_eq_ok():
    """
    O cenário padrão não deve gerar
    recomendações de Equalizador.
    """

    mixer = ScenarioFactory.church_default()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Equalizador"
        for item in result.items
    )


def test_wrong_eq():
    """
    Deve recomendar ajustes quando
    o Equalizador estiver diferente
    do perfil recomendado.
    """

    mixer = ScenarioFactory.wrong_eq()

    result = RecommendationEngine().execute(mixer)

    assert any(
        item.item == "Equalizador"
        for item in result.items
    )


def test_missing_hpf_does_not_affect_eq():
    """
    Alterações no HPF não devem gerar
    recomendações no Equalizador.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = RecommendationEngine().execute(mixer)

    assert not any(
        item.item == "Equalizador"
        for item in result.items
    )


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar
    recomendações de Equalizador.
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



