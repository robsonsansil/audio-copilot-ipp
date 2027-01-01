"""
Audio Copilot 

Teste de integração da configuração padrão da igreja.
"""

from __future__ import annotations

from checklist.engine import ChecklistEngine

from tests.fixtures.sample_presets import SamplePresets


def test_church_default_executes_successfully():
    """
    O checklist deve executar sem lançar exceções.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.church_default()
    )

    assert result is not None


def test_church_default_returns_result():
    """
    O resultado da execução deve existir.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.church_default()
    )

    assert result.total >= 0


def test_church_default_has_no_errors():
    """
    A configuração padrão não deve gerar erros.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.church_default()
    )

    assert not result.has_errors


def test_church_default_contains_channels():
    """
    O preset deve possuir canais.
    """

    mixer = SamplePresets.church_default()

    assert mixer.total_channels > 0


def test_church_default_contains_vocals():
    """
    Deve existir pelo menos um canal vocal.
    """

    mixer = SamplePresets.church_default()

    vocals = [
        channel
        for channel in mixer.channels
        if channel.type.name == "VOCAL"
    ]

    assert len(vocals) > 0


def test_church_default_contains_pulpit():
    """
    Deve existir um canal de púlpito.
    """

    mixer = SamplePresets.church_default()

    assert any(
        channel.type.name == "PULPIT"
        for channel in mixer.channels
    )


def test_church_default_contains_playback():
    """
    Deve existir um canal de playback.
    """

    mixer = SamplePresets.church_default()

    assert any(
        channel.type.name == "PLAYBACK"
        for channel in mixer.channels
    )


def test_church_default_contains_ambient_microphone():
    """
    Deve existir um microfone de ambiente.
    """

    mixer = SamplePresets.church_default()

    assert any(
        channel.type.name == "AMBIENT"
        for channel in mixer.channels
    )


def test_church_default_channel_indexes_are_unique():
    """
    Os índices dos canais devem ser únicos.
    """

    mixer = SamplePresets.church_default()

    indexes = [
        channel.index
        for channel in mixer.channels
    ]

    assert len(indexes) == len(set(indexes))


def test_church_default_all_channels_have_names():
    """
    Todos os canais devem possuir nome.
    """

    mixer = SamplePresets.church_default()

    assert all(
        channel.has_name
        for channel in mixer.channels
    )



