"""

Tests for DiscoveryScheduler.

"""



from src.discovery.enums.scan_mode import (

    ScanMode,

)

from src.discovery.scheduler.discovery_scheduler import (

    DiscoveryScheduler,

)

from src.discovery.scheduler.scheduler_job import (

    SchedulerJob,

)





def test_default_values() -> None:

    """

    Deve criar um Scheduler com valores padrão.

    """



    scheduler = DiscoveryScheduler()



    assert scheduler.mode == ScanMode.PERIODIC

    assert scheduler.enabled is True

    assert scheduler.running is False

    assert scheduler.jobs == []





def test_start() -> None:

    """

    Deve iniciar o Scheduler.

    """



    scheduler = DiscoveryScheduler()



    scheduler.start()



    assert scheduler.running is True

    assert scheduler.is_running() is True





def test_stop() -> None:

    """

    Deve interromper o Scheduler.

    """



    scheduler = DiscoveryScheduler()



    scheduler.start()

    scheduler.stop()



    assert scheduler.running is False

    assert scheduler.is_running() is False





def test_add_job() -> None:

    """

    Deve adicionar um trabalho ao Scheduler.

    """



    scheduler = DiscoveryScheduler()

    job = SchedulerJob()



    scheduler.add_job(job)



    assert scheduler.job_count() == 1

    assert scheduler.jobs[0] is job





def test_clear_jobs() -> None:

    """

    Deve remover todos os trabalhos cadastrados.

    """



    scheduler = DiscoveryScheduler()



    scheduler.add_job(SchedulerJob())

    scheduler.add_job(SchedulerJob())



    assert scheduler.job_count() == 2



    scheduler.clear_jobs()



    assert scheduler.job_count() == 0

    assert scheduler.jobs == []





def test_job_count() -> None:

    """

    Deve retornar a quantidade de trabalhos.

    """



    scheduler = DiscoveryScheduler()



    assert scheduler.job_count() == 0



    scheduler.add_job(SchedulerJob())



    assert scheduler.job_count() == 1





def test_is_running() -> None:

    """

    Deve indicar corretamente o estado do Scheduler.

    """



    scheduler = DiscoveryScheduler()



    assert scheduler.is_running() is False



    scheduler.start()



    assert scheduler.is_running() is True





def test_custom_mode() -> None:

    """

    Deve permitir criar Scheduler com modo personalizado.

    """



    scheduler = DiscoveryScheduler(

        mode=ScanMode.MANUAL,

    )



    assert scheduler.mode == ScanMode.MANUAL





def test_repr() -> None:

    """

    Deve retornar representação textual da classe.

    """



    scheduler = DiscoveryScheduler()



    text = repr(scheduler)



    assert "DiscoveryScheduler" in text

    assert "mode='periodic'" in text

    assert "enabled=True" in text

    assert "running=False" in text

    assert "jobs=0" in text


