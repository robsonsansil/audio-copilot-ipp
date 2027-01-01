"""

Tests for HealthStatistics.

"""



from src.discovery.health.health_statistics import (

    HealthStatistics,

)





def test_default_values():

    """

    Deve criar estatísticas com valores padrão.

    """



    stats = HealthStatistics()



    assert stats.monitored_devices == 0

    assert stats.healthy_devices == 0

    assert stats.unhealthy_devices == 0

    assert stats.checks_performed == 0





def test_health_rate():

    """

    Deve calcular corretamente a taxa de dispositivos saudáveis.

    """



    stats = HealthStatistics(

        monitored_devices=10,

        healthy_devices=8,

    )



    assert stats.health_rate() == 0.8





def test_health_rate_zero():

    """

    Deve retornar 0.0 quando não houver dispositivos monitorados.

    """



    stats = HealthStatistics()



    assert stats.health_rate() == 0.0





def test_unhealthy_rate():

    """

    Deve calcular corretamente a taxa de dispositivos não saudáveis.

    """



    stats = HealthStatistics(

        monitored_devices=10,

        unhealthy_devices=2,

    )



    assert stats.unhealthy_rate() == 0.2





def test_unhealthy_rate_zero():

    """

    Deve retornar 0.0 quando não houver dispositivos monitorados.

    """



    stats = HealthStatistics()



    assert stats.unhealthy_rate() == 0.0





def test_average_checks():

    """

    Deve calcular corretamente a média de verificações.

    """



    stats = HealthStatistics(

        monitored_devices=4,

        checks_performed=20,

    )



    assert stats.average_checks() == 5.0





def test_average_checks_zero():

    """

    Deve retornar 0.0 quando não houver dispositivos monitorados.

    """



    stats = HealthStatistics()



    assert stats.average_checks() == 0.0





def test_repr():

    """

    Deve retornar a representação textual da classe.

    """



    stats = HealthStatistics(

        monitored_devices=5,

        healthy_devices=4,

        unhealthy_devices=1,

        checks_performed=12,

    )



    assert repr(stats) == (

        "HealthStatistics("

        "monitored_devices=5, "

        "healthy_devices=4, "

        "unhealthy_devices=1, "

        "checks_performed=12)"

    )


