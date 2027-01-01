"""

Tests for SchedulerJob.

"""



from src.discovery.enums.scan_mode import (

    ScanMode,

)

from src.discovery.scheduler.scheduler_job import (

    SchedulerJob,

)





def test_default_values() -> None:

    """

    Deve criar um SchedulerJob com valores padrão.

    """



    job = SchedulerJob()



    assert job.name == ""

    assert job.mode == ScanMode.PERIODIC

    assert job.enabled is True





def test_enable() -> None:

    """

    Deve habilitar o trabalho.

    """



    job = SchedulerJob(enabled=False)



    job.enable()



    assert job.enabled is True

    assert job.is_enabled() is True





def test_disable() -> None:

    """

    Deve desabilitar o trabalho.

    """



    job = SchedulerJob()



    job.disable()



    assert job.enabled is False

    assert job.is_enabled() is False





def test_is_enabled_true() -> None:

    """

    Deve indicar que o trabalho está habilitado.

    """



    job = SchedulerJob()



    assert job.is_enabled() is True





def test_is_enabled_false() -> None:

    """

    Deve indicar que o trabalho está desabilitado.

    """



    job = SchedulerJob(enabled=False)



    assert job.is_enabled() is False





def test_has_name_true() -> None:

    """

    Deve indicar que existe um nome definido.

    """



    job = SchedulerJob(name="Periodic Scan")



    assert job.has_name() is True





def test_has_name_false() -> None:

    """

    Deve indicar que não existe nome definido.

    """



    job = SchedulerJob()



    assert job.has_name() is False





def test_reset() -> None:

    """

    Deve restaurar os valores padrão.

    """



    job = SchedulerJob(

        name="Discovery",

        mode=ScanMode.MANUAL,

        enabled=False,

    )



    job.reset()



    assert job.name == ""

    assert job.mode == ScanMode.PERIODIC

    assert job.enabled is True





def test_custom_mode() -> None:

    """

    Deve permitir criar trabalho com modo personalizado.

    """



    job = SchedulerJob(

        mode=ScanMode.MANUAL,

    )



    assert job.mode == ScanMode.MANUAL





def test_repr() -> None:

    """

    Deve retornar representação textual da classe.

    """



    job = SchedulerJob(

        name="Periodic Scan",

    )



    text = repr(job)



    assert "SchedulerJob" in text

    assert "name='Periodic Scan'" in text

    assert "mode='periodic'" in text

    assert "enabled=True" in text


