"""
Audio Copilot 

Testes da PhantomRule.
"""

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


RULE_NAME = "Phantom Power"


def has_warning(result) -> bool:
    """
    Verifica se existe um aviso da PhantomRule.
    """

    return any(
        item.rule == RULE_NAME and item.is_warning
        for item in result.items
    )


def has_success(result) -> bool:
    """
    Verifica se a PhantomRule foi executada com sucesso.
    """

    return any(
        item.rule == RULE_NAME and item.is_success
        for item in result.items
    )


def test_phantom_ok():
    """
    Todos os canais possuem configuração
    correta de Phantom Power.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)


def test_wrong_phantom():
    """
    Detecta Phantom Power habilitado
    onde não deveria.
    """

    mixer = ScenarioFactory.wrong_phantom()

    result = ChecklistEngine().execute(mixer)

    assert has_warning(result)


def test_missing_hpf_does_not_affect_phantom():
    """
    Alterações no HPF não devem interferir
    na validação do Phantom Power.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_missing_compressor_does_not_affect_phantom():
    """
    Alterações no Compressor não devem
    interferir na validação do Phantom Power.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar avisos
    de Phantom Power.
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
    O ChecklistEngine deve retornar um
    ChecklistResult.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert result is not None
    assert hasattr(result, "items")



