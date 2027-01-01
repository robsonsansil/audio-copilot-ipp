"""
Audio Copilot 

Testes da CompressorRule.
"""

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


RULE_NAME = "Compressor"


def has_warning(result) -> bool:
    """
    Verifica se existe um aviso da CompressorRule.
    """

    return any(
        item.rule == RULE_NAME and item.is_warning
        for item in result.items
    )


def has_success(result) -> bool:
    """
    Verifica se a CompressorRule foi executada com sucesso.
    """

    return any(
        item.rule == RULE_NAME and item.is_success
        for item in result.items
    )


def test_compressor_ok():
    """
    Todos os canais possuem configuração
    correta de Compressor.
    """

    mixer = ScenarioFactory.church_default()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)
    assert has_success(result)


def test_missing_compressor():
    """
    Detecta canais sem Compressor quando
    o perfil exige sua utilização.
    """

    mixer = ScenarioFactory.missing_compressor()

    result = ChecklistEngine().execute(mixer)

    assert has_warning(result)


def test_missing_hpf_does_not_affect_compressor():
    """
    Alterações no HPF não devem interferir
    na validação do Compressor.
    """

    mixer = ScenarioFactory.missing_hpf()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_wrong_phantom_does_not_affect_compressor():
    """
    Alterações no Phantom Power não devem
    interferir na validação do Compressor.
    """

    mixer = ScenarioFactory.wrong_phantom()

    result = ChecklistEngine().execute(mixer)

    assert not has_warning(result)


def test_empty_mixer():
    """
    Uma mesa vazia não deve gerar avisos
    de Compressor.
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



