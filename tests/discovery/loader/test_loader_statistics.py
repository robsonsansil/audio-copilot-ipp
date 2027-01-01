"""

Tests for LoaderStatistics.

"""



from src.discovery.loader.loader_statistics import (

    LoaderStatistics,

)





def test_default_values():

    """

    Deve criar estatísticas com valores padrão.

    """



    statistics = LoaderStatistics()



    assert statistics.load_attempts == 0

    assert statistics.loaded == 0

    assert statistics.failed == 0

    assert statistics.unloaded == 0





def test_success_rate():

    """

    Deve calcular corretamente a taxa de sucesso.

    """



    statistics = LoaderStatistics(

        load_attempts=10,

        loaded=8,

    )



    assert statistics.success_rate() == 0.8





def test_success_rate_zero():

    """

    Deve retornar 0.0 quando nenhuma tentativa

    tiver sido realizada.

    """



    statistics = LoaderStatistics()



    assert statistics.success_rate() == 0.0





def test_failure_rate():

    """

    Deve calcular corretamente a taxa de falhas.

    """



    statistics = LoaderStatistics(

        load_attempts=10,

        failed=2,

    )



    assert statistics.failure_rate() == 0.2





def test_failure_rate_zero():

    """

    Deve retornar 0.0 quando nenhuma tentativa

    tiver sido realizada.

    """



    statistics = LoaderStatistics()



    assert statistics.failure_rate() == 0.0





def test_unload_rate():

    """

    Deve calcular corretamente a taxa de descarregamentos.

    """



    statistics = LoaderStatistics(

        load_attempts=10,

        unloaded=4,

    )



    assert statistics.unload_rate() == 0.4





def test_unload_rate_zero():

    """

    Deve retornar 0.0 quando nenhuma tentativa

    tiver sido realizada.

    """



    statistics = LoaderStatistics()



    assert statistics.unload_rate() == 0.0





def test_repr():

    """

    Deve retornar a representação textual do objeto.

    """



    statistics = LoaderStatistics(

        load_attempts=10,

        loaded=8,

        failed=2,

        unloaded=4,

    )



    expected = (

        "LoaderStatistics("

        "load_attempts=10, "

        "loaded=8, "

        "failed=2, "

        "unloaded=4)"

    )



    assert repr(statistics) == expected


