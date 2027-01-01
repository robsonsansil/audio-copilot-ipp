"""
Audio Copilot 

Teste de integração do Checklist Engine.
"""

from __future__ import annotations

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_engine_church_default_is_ok():
    """
    A configuração padrão da igreja não deve gerar erros.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.church_default()
    )

    assert not result.has_errors


def test_engine_detects_missing_hpf():
    """
    Deve detectar canais sem HPF.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.missing_hpf()
    )

    assert result.has_warnings


def test_engine_detects_wrong_hpf_frequency():
    """
    Deve detectar frequência incorreta do HPF.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.wrong_hpf_frequency()
    )

    assert result.has_warnings


def test_engine_detects_missing_compressor():
    """
    Deve detectar ausência do compressor.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.missing_compressor()
    )

    assert result.has_warnings


def test_engine_detects_unnecessary_gate():
    """
    Deve detectar uso incorreto do Gate.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.unnecessary_gate()
    )

    assert result.has_warnings


def test_engine_detects_wrong_phantom():
    """
    Deve detectar Phantom Power incorreto.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.wrong_phantom()
    )

    assert result.has_warnings


def test_engine_detects_missing_aux_sends():
    """
    Deve detectar ausência dos envios AUX.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.no_aux_sends()
    )

    assert result.has_warnings


def test_engine_detects_unnamed_channels():
    """
    Deve detectar canais sem nome.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.unnamed_channels()
    )

    assert result.has_errors


def test_engine_stress_test():
    """
    O motor deve processar uma mesa grande.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.stress_test()
    )

    assert result is not None
    assert result.total >= 0


def test_engine_has_registered_rules():
    """
    O motor deve possuir regras registradas.
    """

    engine = ChecklistEngine()

    assert len(engine.rules) > 0



