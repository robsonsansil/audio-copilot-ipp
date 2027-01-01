"""
Audio Copilot 

Testes da GateRule.
"""

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


RULE_NAME = "Gate"


def has_warning(result) -> bool:
    """
    Verifica se existe um aviso da GateRule.
    """

    return any(
        item.rule == RULE_NAME and item.is_warning
        for item in result.items
    )


def has_success(result) -> bool:
    """
    Verifica se a GateRule foi executada com sucesso.
    """

    return any(
        item.rule == RULE_NAME and item.is_success
        for item in result.items
    )


def test_gate_ok():
    """
    Todos os canais possuem configuração válida de Gate.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)


def test_unnecessary_gate():
    """
    Detecta Gate habilitado onde não deveria.
    """

    mixer = ScenarioFactory.unnecessary_gate()

    result = ChecklistEngine().execute(mixer)

    assert has_warning(result)


def test_missing_hpf_does_not_affect_gate():
    """
    Alterações no HPF não devem interferir
    na validação do Gate.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_missing_compressor_does_not_affect_gate():
    """
    Alterações no compressor não devem interferir
    na validação do Gate.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar avisos.
    """

    mixer = ScenarioFactory.empty()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_stress_mixer():
    """
    Executa a regra em uma mesa com
    grande quantidade de canais.
    """

    mixer = ScenarioFactory.stress_test()

    result = ChecklistEngine().execute(mixer)

    assert result is not None


def test_engine_returns_result():
    """
    O ChecklistEngine deve retornar
    um ChecklistResult.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert result is not None
    assert hasattr(result, "items")



