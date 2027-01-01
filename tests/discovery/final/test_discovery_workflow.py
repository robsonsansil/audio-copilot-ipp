"""

Tests for Discovery Workflow.

"""



from src.discovery.engine.discovery_engine import (

    DiscoveryEngine,

)

from src.discovery.enums.discovery_state import (

    DiscoveryState,

)





def test_workflow_start_execute_stop() -> None:

    """

    Deve executar o fluxo completo do Discovery Engine.

    """



    engine = DiscoveryEngine()



    assert engine.state == DiscoveryState.IDLE

    assert engine.running is False



    engine.start()



    assert engine.running is True

    assert engine.state == DiscoveryState.STARTING



    result = engine.execute()



    assert result.state == DiscoveryState.COMPLETED

    assert engine.state == DiscoveryState.COMPLETED

    assert engine.result_count() == 1



    engine.stop()



    assert engine.running is False

    assert engine.state == DiscoveryState.IDLE





def test_workflow_multiple_executions() -> None:

    """

    Deve permitir múltiplas execuções consecutivas.

    """



    engine = DiscoveryEngine()



    engine.start()



    for _ in range(5):

        result = engine.execute()

        assert result.state == DiscoveryState.COMPLETED



    assert engine.result_count() == 5

    assert engine.last_result() is engine.results[-1]



    engine.stop()



    assert engine.running is False





def test_workflow_clear_results() -> None:

    """

    Deve permitir limpar os resultados durante o fluxo.

    """



    engine = DiscoveryEngine()



    engine.start()



    engine.execute()

    engine.execute()



    assert engine.result_count() == 2



    engine.clear_results()



    assert engine.result_count() == 0

    assert engine.last_result() is None



    engine.execute()



    assert engine.result_count() == 1





def test_workflow_restart() -> None:

    """

    Deve permitir reiniciar o Discovery Engine.

    """



    engine = DiscoveryEngine()



    engine.start()

    engine.execute()

    engine.stop()



    assert engine.running is False

    assert engine.state == DiscoveryState.IDLE



    engine.start()



    assert engine.running is True

    assert engine.state == DiscoveryState.STARTING





def test_workflow_repr() -> None:

    """

    Deve manter a representação textual consistente

    durante o fluxo de trabalho.

    """



    engine = DiscoveryEngine()



    assert repr(engine) == (

        "DiscoveryEngine("

        "state='idle', "

        "running=False, "

        "results=0)"

    )



    engine.start()

    engine.execute()



    assert repr(engine) == (

        "DiscoveryEngine("

        "state='completed', "

        "running=True, "

        "results=1)"

    )


