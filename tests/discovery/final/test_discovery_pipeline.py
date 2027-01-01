"""

Audio Copilot



Device Discovery Engine



Discovery pipeline tests.

"""



from src.discovery.engine.discovery_engine import (

    DiscoveryEngine,

)

from src.discovery.enums.discovery_state import (

    DiscoveryState,

)





def test_default_values() -> None:

    """

    Deve criar o Discovery Engine com os valores padrão.

    """



    engine = DiscoveryEngine()



    assert engine.state == DiscoveryState.IDLE

    assert engine.running is False

    assert engine.results == []





def test_complete_pipeline() -> None:

    """

    Deve executar um ciclo completo do pipeline.

    """



    engine = DiscoveryEngine()



    engine.start()



    result = engine.execute()



    assert result.state == DiscoveryState.COMPLETED

    assert engine.result_count() == 1

    assert engine.last_result() is result

    assert engine.state == DiscoveryState.COMPLETED





def test_stop_pipeline() -> None:

    """

    Deve interromper o pipeline corretamente.

    """



    engine = DiscoveryEngine()



    engine.start()

    engine.stop()



    assert engine.running is False

    assert engine.state == DiscoveryState.IDLE





def test_clear_results() -> None:

    """

    Deve limpar todos os resultados do pipeline.

    """



    engine = DiscoveryEngine()



    engine.start()

    engine.execute()



    assert engine.result_count() == 1



    engine.clear_results()



    assert engine.result_count() == 0

    assert engine.last_result() is None





def test_execute_multiple_cycles() -> None:

    """

    Deve armazenar múltiplas execuções.

    """



    engine = DiscoveryEngine()



    engine.start()



    engine.execute()

    engine.execute()

    engine.execute()



    assert engine.result_count() == 3

    assert engine.last_result() is engine.results[-1]





def test_repr() -> None:

    """

    Deve retornar a representação textual do pipeline.

    """



    engine = DiscoveryEngine()



    assert repr(engine) == (

        "DiscoveryEngine("

        "state='idle', "

        "running=False, "

        "results=0)"

    )


