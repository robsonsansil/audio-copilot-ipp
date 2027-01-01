"""

Audio Copilot



Device Discovery Engine



Health report tests.

"""



from src.discovery.health.health_report import HealthReport

from src.discovery.models.connection_info import ConnectionInfo

from src.discovery.models.device_identity import DeviceIdentity

from src.discovery.models.discovered_device import DiscoveredDevice





def create_device() -> DiscoveredDevice:

    """

    Cria um dispositivo para testes.

    """



    return DiscoveredDevice(

        device_id="device-001",

        identity=DeviceIdentity(

            manufacturer="Soundcraft",

            family="Ui",

            model="Ui24R",

        ),

        connection=ConnectionInfo(

            ip_address="192.168.0.10",

            port=80,

        ),

    )





def test_default_values() -> None:

    """

    Deve criar um relatório com valores padrão.

    """



    report = HealthReport()



    assert report.device is None

    assert report.healthy is False

    assert report.message == ""





def test_has_device_true() -> None:

    """

    Deve indicar quando existe um dispositivo associado.

    """



    report = HealthReport(

        device=create_device(),

    )



    assert report.has_device() is True





def test_has_device_false() -> None:

    """

    Deve indicar quando não existe dispositivo associado.

    """



    report = HealthReport()



    assert report.has_device() is False





def test_is_healthy_true() -> None:

    """

    Deve indicar quando o dispositivo está saudável.

    """



    report = HealthReport(

        healthy=True,

    )



    assert report.is_healthy() is True





def test_is_healthy_false() -> None:

    """

    Deve indicar quando o dispositivo não está saudável.

    """



    report = HealthReport()



    assert report.is_healthy() is False





def test_reset() -> None:

    """

    Deve restaurar o relatório ao estado inicial.

    """



    report = HealthReport(

        device=create_device(),

        healthy=True,

        message="OK",

    )



    report.reset()



    assert report.device is None

    assert report.healthy is False

    assert report.message == ""





def test_repr() -> None:

    """

    Deve retornar uma representação textual da classe.

    """



    report = HealthReport(

        healthy=True,

        message="Healthy",

    )



    representation = repr(report)



    assert "HealthReport" in representation

    assert "healthy=True" in representation

    assert "Healthy" in representation


