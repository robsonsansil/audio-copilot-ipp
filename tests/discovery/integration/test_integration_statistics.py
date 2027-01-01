"""

Tests for IntegrationStatistics.

"""



from src.discovery.integration.integration_statistics import (

    IntegrationStatistics,

)





def test_default_values() -> None:

    """

    Deve criar as estatísticas com os valores padrão.

    """



    statistics = IntegrationStatistics()



    assert statistics.integrations == 0

    assert statistics.successful == 0

    assert statistics.failed == 0

    assert statistics.cancelled == 0





def test_success_rate() -> None:

    """

    Deve calcular corretamente a taxa de sucesso.

    """



    statistics = IntegrationStatistics(

        integrations=10,

        successful=8,

    )



    assert statistics.success_rate() == 0.8





def test_success_rate_zero() -> None:

    """

    Deve retornar 0.0 quando não houver integrações.

    """



    statistics = IntegrationStatistics()



    assert statistics.success_rate() == 0.0





def test_failure_rate() -> None:

    """

    Deve calcular corretamente a taxa de falhas.

    """



    statistics = IntegrationStatistics(

        integrations=10,

        failed=2,

    )



    assert statistics.failure_rate() == 0.2





def test_failure_rate_zero() -> None:

    """

    Deve retornar 0.0 quando não houver integrações.

    """



    statistics = IntegrationStatistics()



    assert statistics.failure_rate() == 0.0





def test_cancellation_rate() -> None:

    """

    Deve calcular corretamente a taxa de cancelamentos.

    """



    statistics = IntegrationStatistics(

        integrations=10,

        cancelled=3,

    )



    assert statistics.cancellation_rate() == 0.3





def test_cancellation_rate_zero() -> None:

    """

    Deve retornar 0.0 quando não houver integrações.

    """



    statistics = IntegrationStatistics()



    assert statistics.cancellation_rate() == 0.0





def test_repr() -> None:

    """

    Deve retornar uma representação textual das estatísticas.

    """



    statistics = IntegrationStatistics()



    assert repr(statistics) == (

        "IntegrationStatistics("

        "integrations=0, "

        "successful=0, "

        "failed=0, "

        "cancelled=0)"

    )


