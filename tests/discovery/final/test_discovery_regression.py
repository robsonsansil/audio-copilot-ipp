"""

Audio Copilot



Device Discovery Engine



Regression tests for the Discovery Engine.

"""



from src.discovery.engine.discovery_engine import (

    DiscoveryEngine,

)

from src.discovery.enums.discovery_state import (

    DiscoveryState,

)

from src.discovery.integration.discovery_integration import (

    DiscoveryIntegration,

)





def test_engine_starts_and_stops() -> None:

    """

    Garante que o ciclo básico de inicialização

    permaneça estável.

    """



    engine = DiscoveryEngine()



    assert engine.running is False

    assert engine.state == DiscoveryState.IDLE



    engine.start()



    assert engine.running is True

    assert engine.state == DiscoveryState.STARTING



    engine.stop()



    assert engine.running is False

    assert engine.state == DiscoveryState.IDLE





def test_engine_execution_regression() -> None:

    """

    Garante que uma execução continue produzindo

    um resultado consistente.

    """



    engine = DiscoveryEngine()



    engine.start()



    result = engine.execute()



    assert result.state == DiscoveryState.COMPLETED

    assert result.successful is False

    assert engine.state == DiscoveryState.COMPLETED

    assert engine.result_count() == 1





def test_engine_multiple_executions_regression() -> None:

    """

    Garante estabilidade em múltiplas execuções.

    """



    engine = DiscoveryEngine()



    engine.start()



    engine.execute()

    engine.execute()

    engine.execute()



    assert engine.result_count() == 3

    assert engine.last_result() is engine.results[-1]





def test_engine_clear_results_regression() -> None:

    """

    Garante que a limpeza dos resultados permaneça

    funcionando corretamente.

    """



    engine = DiscoveryEngine()



    engine.start()



    engine.execute()

    engine.execute()



    assert engine.result_count() == 2



    engine.clear_results()



    assert engine.result_count() == 0

    assert engine.last_result() is None





def test_integration_execution_regression() -> None:

    """

    Garante que a integração permaneça retornando

    um resultado consistente.

    """



    integration = DiscoveryIntegration()



    result = integration.integrate()



    assert result is False

    assert integration.is_integrated() is False





def test_integration_reset_regression() -> None:

    """

    Garante que o reset da integração mantenha

    o estado inicial.

    """



    integration = DiscoveryIntegration()



    integration.integrate()



    integration.reset()



    assert integration.is_integrated() is False





def test_engine_repr_regression() -> None:

    """

    Garante estabilidade da representação textual

    do Discovery Engine.

    """



    engine = DiscoveryEngine()



    assert repr(engine) == (

        "DiscoveryEngine("

        "state='idle', "

        "running=False, "

        "results=0)"

    )





def test_integration_repr_regression() -> None:

    """

    Garante estabilidade da representação textual

    da Discovery Integration.

    """



    integration = DiscoveryIntegration()



    assert repr(integration) == (

        "DiscoveryIntegration("

        "integrated=False)"

    )


