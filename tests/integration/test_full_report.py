"""
Audio Copilot 

Teste de integração do relatório completo do Checklist.
"""

from __future__ import annotations

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_full_report_default_scenario():
    """
    O cenário padrão deve produzir um relatório válido.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.church_default()
    )

    assert result is not None
    assert result.total >= 0


def test_full_report_missing_hpf():
    """
    Deve gerar advertências para HPF ausente.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.missing_hpf()
    )

    assert result.has_warnings


def test_full_report_wrong_hpf_frequency():
    """
    Deve detectar frequência incorreta do HPF.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.wrong_hpf_frequency()
    )

    assert result.has_warnings


def test_full_report_missing_compressor():
    """
    Deve detectar ausência do compressor.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.missing_compressor()
    )

    assert result.has_warnings


def test_full_report_wrong_phantom():
    """
    Deve detectar Phantom Power incorreto.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.wrong_phantom()
    )

    assert result.has_warnings


def test_full_report_unnecessary_gate():
    """
    Deve detectar uso inadequado do Gate.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.unnecessary_gate()
    )

    assert result.has_warnings


def test_full_report_missing_aux_sends():
    """
    Deve detectar ausência dos envios AUX.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.no_aux_sends()
    )

    assert result.has_warnings


def test_full_report_unnamed_channels():
    """
    Deve detectar canais sem nome.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.unnamed_channels()
    )

    assert result.has_errors


def test_full_report_contains_items():
    """
    O relatório deve conter itens quando houver inconsistências.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.missing_hpf()
    )

    assert result.total > 0


def test_full_report_all_items_have_rule_name():
    """
    Todos os itens devem informar a regra responsável.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.missing_hpf()
    )

    assert all(
        item.rule is not None
        for item in result.items
    )



