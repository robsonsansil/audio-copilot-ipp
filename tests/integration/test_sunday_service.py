"""
Audio Copilot 

Teste de integração do cenário de culto.
"""

from __future__ import annotations

from checklist.engine import ChecklistEngine

from tests.fixtures.sample_presets import SamplePresets


def test_sunday_service_executes_successfully():
    """
    O checklist deve executar normalmente.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.sunday_service()
    )

    assert result is not None


def test_sunday_service_returns_result():
    """
    Deve retornar um ChecklistResult válido.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.sunday_service()
    )

    assert result.total >= 0


def test_sunday_service_has_no_errors():
    """
    O cenário padrão do culto não deve gerar erros.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        SamplePresets.sunday_service()
    )

    assert not result.has_errors


def test_sunday_service_has_channels():
    """
    A mesa deve possuir canais.
    """

    mixer = SamplePresets.sunday_service()

    assert mixer.total_channels > 0


def test_sunday_service_has_enabled_channels():
    """
    Deve existir pelo menos um canal habilitado.
    """

    mixer = SamplePresets.sunday_service()

    assert len(mixer.enabled_channels) > 0


def test_sunday_service_contains_vocals():
    """
    Deve possuir canais vocais.
    """

    mixer = SamplePresets.sunday_service()

    assert any(
        channel.type.name == "VOCAL"
        for channel in mixer.channels
    )


def test_sunday_service_contains_pulpit():
    """
    Deve possuir canal de púlpito.
    """

    mixer = SamplePresets.sunday_service()

    assert any(
        channel.type.name == "PULPIT"
        for channel in mixer.channels
    )


def test_sunday_service_contains_playback():
    """
    Deve possuir canal de playback.
    """

    mixer = SamplePresets.sunday_service()

    assert any(
        channel.type.name == "PLAYBACK"
        for channel in mixer.channels
    )


def test_sunday_service_contains_ambient_microphone():
    """
    Deve possuir microfone de ambiente.
    """

    mixer = SamplePresets.sunday_service()

    assert any(
        channel.type.name == "AMBIENT"
        for channel in mixer.channels
    )


def test_sunday_service_all_channels_have_names():
    """
    Todos os canais devem possuir nome.
    """

    mixer = SamplePresets.sunday_service()

    assert all(
        channel.has_name
        for channel in mixer.channels
    )



