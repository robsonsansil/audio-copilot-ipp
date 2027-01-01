"""
Audio Copilot 

Teste de desempenho do Checklist Engine.
"""

from __future__ import annotations

import time

from checklist.engine import ChecklistEngine

from tests.fixtures.scenarios import ScenarioFactory


def test_stress_64_channels():
    """
    O Checklist deve processar uma mesa com 64 canais.
    """

    engine = ChecklistEngine()

    mixer = ScenarioFactory.stress_test()

    result = engine.execute(mixer)

    assert result is not None
    assert mixer.total_channels == 64


def test_stress_execution_time():
    """
    A execução deve ocorrer em tempo aceitável.
    """

    engine = ChecklistEngine()

    mixer = ScenarioFactory.stress_test()

    start = time.perf_counter()

    engine.execute(mixer)

    elapsed = time.perf_counter() - start

    #
    # O valor é propositalmente folgado para
    # evitar falsos negativos em máquinas lentas.
    #

    assert elapsed < 1.0


def test_stress_multiple_executions():
    """
    O Checklist deve executar repetidamente sem falhas.
    """

    engine = ChecklistEngine()

    mixer = ScenarioFactory.stress_test()

    for _ in range(100):

        result = engine.execute(mixer)

        assert result is not None


def test_stress_result_consistency():
    """
    Execuções consecutivas devem produzir
    a mesma quantidade de itens.
    """

    engine = ChecklistEngine()

    mixer = ScenarioFactory.stress_test()

    result1 = engine.execute(mixer)
    result2 = engine.execute(mixer)

    assert result1.total == result2.total


def test_stress_large_channel_count():
    """
    Todos os 64 canais devem estar presentes.
    """

    mixer = ScenarioFactory.stress_test()

    assert len(mixer.channels) == 64


def test_stress_all_channels_have_unique_indexes():
    """
    Todos os canais devem possuir índices únicos.
    """

    mixer = ScenarioFactory.stress_test()

    indexes = [
        channel.index
        for channel in mixer.channels
    ]

    assert len(indexes) == len(set(indexes))


def test_stress_all_channels_have_names():
    """
    Todos os canais devem possuir nome.
    """

    mixer = ScenarioFactory.stress_test()

    assert all(
        channel.has_name
        for channel in mixer.channels
    )


def test_stress_engine_rules_registered():
    """
    O motor deve possuir regras registradas.
    """

    engine = ChecklistEngine()

    assert len(engine.rules) > 0


def test_stress_result_object_created():
    """
    O Checklist deve sempre retornar um resultado.
    """

    engine = ChecklistEngine()

    result = engine.execute(
        ScenarioFactory.stress_test()
    )

    assert result is not None


def test_stress_no_execution_exception():
    """
    A execução completa não deve lançar exceções.
    """

    engine = ChecklistEngine()

    mixer = ScenarioFactory.stress_test()

    try:
        engine.execute(mixer)
    except Exception as exc:
        raise AssertionError(
            f"Falha durante teste de desempenho: {exc}"
        )



