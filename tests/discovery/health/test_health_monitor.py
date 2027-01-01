"""

Audio Copilot



Device Discovery Engine



Tests for HealthMonitor.

"""



from src.discovery.health.health_monitor import (

    HealthMonitor,

)

from src.discovery.health.health_report import (

    HealthReport,

)





def test_default_values() -> None:

    """

    Deve criar um monitor com valores padrão.

    """



    monitor = HealthMonitor()



    assert monitor.enabled is True

    assert monitor.monitoring is False

    assert monitor.reports == []





def test_start() -> None:

    """

    Deve iniciar o monitoramento.

    """



    monitor = HealthMonitor()



    monitor.start()



    assert monitor.monitoring is True

    assert monitor.is_monitoring() is True





def test_stop() -> None:

    """

    Deve interromper o monitoramento.

    """



    monitor = HealthMonitor(

        monitoring=True,

    )



    monitor.stop()



    assert monitor.monitoring is False

    assert monitor.is_monitoring() is False





def test_add_report() -> None:

    """

    Deve adicionar um relatório.

    """



    monitor = HealthMonitor()

    report = HealthReport()



    monitor.add_report(report)



    assert monitor.report_count() == 1

    assert monitor.reports[0] is report





def test_clear_reports() -> None:

    """

    Deve remover todos os relatórios.

    """



    monitor = HealthMonitor()



    monitor.add_report(HealthReport())

    monitor.add_report(HealthReport())



    assert monitor.report_count() == 2



    monitor.clear_reports()



    assert monitor.report_count() == 0

    assert monitor.reports == []





def test_report_count() -> None:

    """

    Deve retornar corretamente a quantidade de relatórios.

    """



    monitor = HealthMonitor()



    assert monitor.report_count() == 0



    monitor.add_report(HealthReport())



    assert monitor.report_count() == 1





def test_is_monitoring_true() -> None:

    """

    Deve indicar que o monitor está em execução.

    """



    monitor = HealthMonitor(

        monitoring=True,

    )



    assert monitor.is_monitoring() is True





def test_is_monitoring_false() -> None:

    """

    Deve indicar que o monitor não está em execução.

    """



    monitor = HealthMonitor()



    assert monitor.is_monitoring() is False





def test_repr() -> None:

    """

    Deve retornar uma representação textual válida.

    """



    monitor = HealthMonitor()



    monitor.add_report(HealthReport())



    representation = repr(monitor)



    assert "HealthMonitor" in representation

    assert "enabled=True" in representation

    assert "monitoring=False" in representation

    assert "reports=1" in representation


