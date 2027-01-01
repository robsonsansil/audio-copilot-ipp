"""
Audio Copilot 

Teste de integração do cenário de ensaio.
"""

from __future__ import annotations

from checklist.engine import ChecklistEngine

from tests.fixtures.sample_presets import SamplePresets


def test_rehearsal_executes_successfully():
    """
    O checklist deve executar normalmente.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.rehearsal()
    )

    assert result is not None


def test_rehearsal_returns_result():
    """
    Deve retornar um ChecklistResult válido.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.rehearsal()
    )

    assert result.total >= 0


def test_rehearsal_has_no_errors():
    """
    O cenário de ensaio não deve gerar erros.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.rehearsal()
    )

    assert not result.has_errors


def test_rehearsal_has_channels():
    """
    A mesa deve possuir canais.
    """

    mixer = SamplePresets.rehearsal()

    assert mixer.total_channels > 0


def test_rehearsal_has_enabled_channels():
    """
    Deve existir pelo menos um canal habilitado.
    """

    mixer = SamplePresets.rehearsal()

    assert len(mixer.enabled_channels) > 0


def test_rehearsal_compressors_are_disabled():
    """
    Durante o ensaio os compressores devem iniciar desabilitados.
    """

    mixer = SamplePresets.rehearsal()

    assert all(
        not channel.compressor.enabled
        for channel in mixer.channels
    )


def test_rehearsal_contains_vocals():
    """
    Deve possuir canais vocais.
    """

    mixer = SamplePresets.rehearsal()

    assert any(
        channel.type.name == "VOCAL"
        for channel in mixer.channels
    )


def test_rehearsal_contains_pulpit():
    """
    Deve possuir canal de púlpito.
    """

    mixer = SamplePresets.rehearsal()

    assert any(
        channel.type.name == "PULPIT"
        for channel in mixer.channels
    )


def test_rehearsal_contains_playback():
    """
    Deve possuir canal de playback.
    """

    mixer = SamplePresets.rehearsal()

    assert any(
        channel.type.name == "PLAYBACK"
        for channel in mixer.channels
    )


def test_rehearsal_all_channels_have_names():
    """
    Todos os canais devem possuir nome.
    """

    mixer = SamplePresets.rehearsal()

    assert all(
        channel.has_name
        for channel in mixer.channels
    )



