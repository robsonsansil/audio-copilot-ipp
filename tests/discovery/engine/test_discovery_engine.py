"""

Tests for DiscoveryEngine.

"""



from src.discovery.engine.discovery_engine import (

    DiscoveryEngine,

)

from src.discovery.engine.engine_result import (

    EngineResult,

)

from src.discovery.enums.discovery_state import (

    DiscoveryState,

)





def test_default_values():

    """

    Deve criar o Discovery Engine com valores padrão.

    """



    engine = DiscoveryEngine()



    assert engine.state == DiscoveryState.IDLE

    assert engine.running is False

    assert engine.results == []





def test_start():

    """

    Deve iniciar o Discovery Engine.

    """



    engine = DiscoveryEngine()



    engine.start()



    assert engine.running is True

    assert engine.state == DiscoveryState.STARTING

    assert engine.is_running() is True





def test_stop():

    """

    Deve interromper o Discovery Engine.

    """



    engine = DiscoveryEngine()



    engine.start()

    engine.stop()



    assert engine.running is False

    assert engine.state == DiscoveryState.IDLE

    assert engine.is_running() is False





def test_execute():

    """

    Deve executar um ciclo de descoberta.

    """



    engine = DiscoveryEngine()



    result = engine.execute()



    assert isinstance(result, EngineResult)

    assert result.state == DiscoveryState.COMPLETED

    assert engine.state == DiscoveryState.COMPLETED

    assert engine.result_count() == 1

    assert engine.last_result() is result





def test_last_result():

    """

    Deve retornar o último resultado produzido.

    """



    engine = DiscoveryEngine()



    result1 = engine.execute()

    result2 = engine.execute()



    assert engine.last_result() is result2

    assert engine.last_result() is not result1





def test_last_result_empty():

    """

    Deve retornar None quando não houver resultados.

    """



    engine = DiscoveryEngine()



    assert engine.last_result() is None





def test_clear_results():

    """

    Deve remover todos os resultados armazenados.

    """



    engine = DiscoveryEngine()



    engine.execute()

    engine.execute()



    assert engine.result_count() == 2



    engine.clear_results()



    assert engine.result_count() == 0

    assert engine.results == []

    assert engine.last_result() is None





def test_result_count():

    """

    Deve retornar corretamente a quantidade de resultados.

    """



    engine = DiscoveryEngine()



    assert engine.result_count() == 0



    engine.execute()



    assert engine.result_count() == 1



    engine.execute()



    assert engine.result_count() == 2





def test_is_running():

    """

    Deve informar corretamente o estado de execução.

    """



    engine = DiscoveryEngine()



    assert engine.is_running() is False



    engine.start()



    assert engine.is_running() is True



    engine.stop()



    assert engine.is_running() is False





def test_repr():

    """

    Deve retornar a representação textual da classe.

    """



    engine = DiscoveryEngine()



    assert repr(engine) == (

        "DiscoveryEngine("

        "state='idle', "

        "running=False, "

        "results=0)"

    )



    engine.execute()



    assert repr(engine) == (

        "DiscoveryEngine("

        "state='completed', "

        "running=False, "

        "results=1)"

    )


