"""
Audio Copilot 

Testes da EqRule.
"""

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


RULE_NAME = "Equalizer"


def has_warning(result) -> bool:
    """
    Verifica se existe um aviso da EqRule.
    """

    return any(
        item.rule == RULE_NAME and item.is_warning
        for item in result.items
    )


def has_success(result) -> bool:
    """
    Verifica se a EqRule foi executada com sucesso.
    """

    return any(
        item.rule == RULE_NAME and item.is_success
        for item in result.items
    )


def test_eq_ok():
    """
    Todos os canais possuem equalização válida.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)


def test_missing_hpf_does_not_affect_eq():
    """
    Alterações no HPF não devem interferir
    na validação do Equalizador.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_missing_compressor_does_not_affect_eq():
    """
    Alterações no compressor não devem interferir
    na validação do Equalizador.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_rehearsal_does_not_affect_eq():
    """
    O cenário de ensaio não deve gerar
    avisos de Equalizador.
    """

    mixer = ScenarioFactory.rehearsal()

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



