"""
Audio Copilot 

Testes da HpfRule.
"""

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


RULE_NAME = "High Pass Filter"


def has_warning(result) -> bool:
    """
    Verifica se existe um aviso da HPF Rule.
    """

    return any(
        item.rule == RULE_NAME and item.is_warning
        for item in result.items
    )


def has_success(result) -> bool:
    """
    Verifica se a HPF Rule foi executada com sucesso.
    """

    return any(
        item.rule == RULE_NAME and item.is_success
        for item in result.items
    )


def test_hpf_ok():
    """
    Todos os canais estão configurados corretamente.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)


def test_missing_hpf():
    """
    Detecta vozes sem HPF.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = ChecklistEngine().execute(mixer)

    assert has_warning(result)


def test_rehearsal_without_compressor_does_not_affect_hpf():
    """
    Alterações de compressor não devem interferir
    na validação do HPF.
    """

    mixer = ScenarioFactory.rehearsal()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar avisos de HPF.
    """

    mixer = ScenarioFactory.empty()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_stress_mixer():
    """
    Executa a regra em uma mesa grande.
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
    assert hasattr(result, "items")



