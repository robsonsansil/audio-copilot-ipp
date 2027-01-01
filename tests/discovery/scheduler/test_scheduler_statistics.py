"""

Audio Copilot



Device Discovery Engine



Tests for SchedulerStatistics.

"""



from src.discovery.scheduler.scheduler_statistics import (

    SchedulerStatistics,

)





def test_default_values():

    """

    Deve criar estatísticas com valores padrão.

    """



    statistics = SchedulerStatistics()



    assert statistics.scheduled_jobs == 0

    assert statistics.executed_jobs == 0

    assert statistics.failed_jobs == 0

    assert statistics.cancelled_jobs == 0





def test_success_rate():

    """

    Deve calcular corretamente a taxa de sucesso.

    """



    statistics = SchedulerStatistics(

        scheduled_jobs=10,

        executed_jobs=8,

    )



    assert statistics.success_rate() == 0.8





def test_success_rate_zero():

    """

    Deve retornar 0.0 quando não existirem jobs.

    """



    statistics = SchedulerStatistics()



    assert statistics.success_rate() == 0.0





def test_failure_rate():

    """

    Deve calcular corretamente a taxa de falhas.

    """



    statistics = SchedulerStatistics(

        scheduled_jobs=10,

        failed_jobs=2,

    )



    assert statistics.failure_rate() == 0.2





def test_failure_rate_zero():

    """

    Deve retornar 0.0 quando não existirem jobs.

    """



    statistics = SchedulerStatistics()



    assert statistics.failure_rate() == 0.0





def test_cancellation_rate():

    """

    Deve calcular corretamente a taxa de cancelamentos.

    """



    statistics = SchedulerStatistics(

        scheduled_jobs=10,

        cancelled_jobs=3,

    )



    assert statistics.cancellation_rate() == 0.3





def test_cancellation_rate_zero():

    """

    Deve retornar 0.0 quando não existirem jobs.

    """



    statistics = SchedulerStatistics()



    assert statistics.cancellation_rate() == 0.0





def test_repr():

    """

    Deve retornar uma representação textual válida.

    """



    statistics = SchedulerStatistics(

        scheduled_jobs=10,

        executed_jobs=8,

        failed_jobs=1,

        cancelled_jobs=1,

    )



    representation = repr(statistics)



    assert "SchedulerStatistics" in representation

    assert "scheduled_jobs=10" in representation

    assert "executed_jobs=8" in representation

    assert "failed_jobs=1" in representation

    assert "cancelled_jobs=1" in representation


