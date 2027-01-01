"""

Audio Copilot



Device Discovery Engine



Tests for driver resolver statistics.

"""



from src.discovery.resolver.resolver_statistics import (

    ResolverStatistics,

)





def test_default_values():

    """

    Deve criar estatísticas com valores padrão.

    """



    statistics = ResolverStatistics()



    assert statistics.resolved == 0

    assert statistics.compatible == 0

    assert statistics.incompatible == 0

    assert statistics.unresolved == 0





def test_success_rate():

    """

    Deve calcular corretamente a taxa de sucesso.

    """



    statistics = ResolverStatistics(

        resolved=10,

        compatible=8,

    )



    assert statistics.success_rate() == 0.8





def test_success_rate_zero():

    """

    Deve retornar 0.0 quando não houver resoluções.

    """



    statistics = ResolverStatistics()



    assert statistics.success_rate() == 0.0





def test_failure_rate():

    """

    Deve calcular corretamente a taxa de incompatibilidade.

    """



    statistics = ResolverStatistics(

        resolved=10,

        incompatible=2,

    )



    assert statistics.failure_rate() == 0.2





def test_failure_rate_zero():

    """

    Deve retornar 0.0 quando não houver resoluções.

    """



    statistics = ResolverStatistics()



    assert statistics.failure_rate() == 0.0





def test_unresolved_rate():

    """

    Deve calcular corretamente a taxa de resoluções

    não concluídas.

    """



    statistics = ResolverStatistics(

        resolved=10,

        unresolved=3,

    )



    assert statistics.unresolved_rate() == 0.3





def test_unresolved_rate_zero():

    """

    Deve retornar 0.0 quando não houver resoluções.

    """



    statistics = ResolverStatistics()



    assert statistics.unresolved_rate() == 0.0





def test_repr():

    """

    Deve retornar a representação textual da classe.

    """



    statistics = ResolverStatistics(

        resolved=20,

        compatible=16,

        incompatible=3,

        unresolved=1,

    )



    expected = (

        "ResolverStatistics("

        "resolved=20, "

        "compatible=16, "

        "incompatible=3, "

        "unresolved=1)"

    )



    assert repr(statistics) == expected


