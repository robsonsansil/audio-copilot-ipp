"""
Audio Copilot 
Testes da ChannelClassificationRule.
"""

from checklist.engine import ChecklistEngine
from checklist.level import ChecklistLevel
from checklist.channel_type import ChannelType
from tests.fixtures.scenarios import ScenarioFactory


def has_warning(result) -> bool:
    """
    Verifica se existem avisos.
    """

    return any(
        item.level == ChecklistLevel.WARNING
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


def test_channel_classification_ok():
    """
    Todos os canais devem ser classificados.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)

    assert mixer.channels[0].type == ChannelType.VOCAL
    assert mixer.channels[1].type == ChannelType.VOCAL
    assert mixer.channels[2].type == ChannelType.PULPIT
    assert mixer.channels[3].type == ChannelType.ACOUSTIC_GUITAR
    assert mixer.channels[4].type == ChannelType.ELECTRIC_GUITAR
    assert mixer.channels[5].type == ChannelType.BASS
    assert mixer.channels[6].type == ChannelType.KEYBOARD
    assert mixer.channels[7].type == ChannelType.CAJON
    assert mixer.channels[8].type == ChannelType.PLAYBACK
    assert mixer.channels[9].type == ChannelType.AMBIENT


def test_unknown_channel():
    """
    Um canal desconhecido deve gerar aviso.
    """

    mixer = ScenarioFactory.church_default()

    mixer.channels[0].name = "Equipamento XYZ"

    result = ChecklistEngine().execute(mixer)

    assert has_warning(result)

    assert mixer.channels[0].type == ChannelType.UNKNOWN


def test_empty_mixer():
    """
    Uma mesa sem canais é considerada válida.
    """

    mixer = ScenarioFactory.empty()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)


def test_stress_mixer():
    """
    Executa a classificação em uma mesa com muitos canais.
    """

    mixer = ScenarioFactory.stress_test()

    result = ChecklistEngine().execute(mixer)

    assert result is not None


def test_engine_returns_result():
    """
    O ChecklistEngine deve retornar um ChecklistResult.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert result is not None



