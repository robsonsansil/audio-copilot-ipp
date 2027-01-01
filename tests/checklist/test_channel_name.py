"""
Audio Copilot 
Testes da ChannelNameRule.
"""

from checklist.engine import ChecklistEngine
from checklist.level import ChecklistLevel
from tests.fixtures.scenarios import ScenarioFactory


def has_error(result) -> bool:
    """
    Verifica se existem erros.
    """

    return any(
        item.level == ChecklistLevel.ERROR
        for item in result.items
    )


def has_success(result) -> bool:
    """
    Verifica se existem sucessos.
    """

    return any(
        item.level == ChecklistLevel.SUCCESS
        for item in result.items
    )


def test_channel_names_ok():
    """
    Todos os canais possuem nome.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_error(result)
    assert has_success(result)


def test_channel_without_name():
    """
    Um canal sem nome deve gerar erro.
    """

    mixer = ScenarioFactory.church_default()

    mixer.channels[0].name = ""

    result = ChecklistEngine().execute(mixer)

    assert has_error(result)


def test_channel_with_blank_name():
    """
    Um canal contendo apenas espaços
    deve gerar erro.
    """

    mixer = ScenarioFactory.church_default()

    mixer.channels[0].name = "     "

    result = ChecklistEngine().execute(mixer)

    assert has_error(result)


def test_empty_mixer():
    """
    Uma mesa sem canais é considerada válida.
    """

    mixer = ScenarioFactory.empty()

    result = ChecklistEngine().execute(mixer)

    assert not has_error(result)
    assert has_success(result)


def test_stress_mixer():
    """
    Executa a regra em uma mesa com muitos canais.
    """

    mixer = ScenarioFactory.stress_test()

    result = ChecklistEngine().execute(mixer)

    assert result is not None


def test_engine_returns_result():
    """
    O ChecklistEngine sempre retorna
    um ChecklistResult.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert result is not None



