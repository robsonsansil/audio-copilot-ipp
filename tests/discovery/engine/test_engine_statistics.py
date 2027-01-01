"""

Tests for EngineStatistics.

"""



from src.discovery.engine.engine_statistics import (

    EngineStatistics,

)





def test_default_values():

    """

    Deve criar estatísticas com valores padrão.

    """



    stats = EngineStatistics()



    assert stats.executions == 0

    assert stats.successful == 0

    assert stats.failed == 0

    assert stats.cancelled == 0





def test_success_rate():

    """

    Deve calcular corretamente a taxa de sucesso.

    """



    stats = EngineStatistics(

        executions=10,

        successful=8,

    )



    assert stats.success_rate() == 0.8





def test_success_rate_zero():

    """

    Deve retornar 0.0 quando não houver execuções.

    """



    stats = EngineStatistics()



    assert stats.success_rate() == 0.0





def test_failure_rate():

    """

    Deve calcular corretamente a taxa de falhas.

    """



    stats = EngineStatistics(

        executions=10,

        failed=2,

    )



    assert stats.failure_rate() == 0.2





def test_failure_rate_zero():

    """

    Deve retornar 0.0 quando não houver execuções.

    """



    stats = EngineStatistics()



    assert stats.failure_rate() == 0.0





def test_cancellation_rate():

    """

    Deve calcular corretamente a taxa de cancelamentos.

    """



    stats = EngineStatistics(

        executions=10,

        cancelled=3,

    )



    assert stats.cancellation_rate() == 0.3





def test_cancellation_rate_zero():

    """

    Deve retornar 0.0 quando não houver execuções.

    """



    stats = EngineStatistics()



    assert stats.cancellation_rate() == 0.0





def test_repr():

    """

    Deve retornar a representação textual da classe.

    """



    stats = EngineStatistics(

        executions=10,

        successful=8,

        failed=1,

        cancelled=1,

    )



    assert repr(stats) == (

        "EngineStatistics("

        "executions=10, "

        "successful=8, "

        "failed=1, "

        "cancelled=1)"

    )


