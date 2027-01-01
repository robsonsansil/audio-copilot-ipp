"""

Audio Copilot



Device Discovery Engine



Discovery result model tests.

"""



from src.discovery.enums.discovery_state import DiscoveryState

from src.discovery.models.discovered_device import DiscoveredDevice

from src.discovery.models.discovery_result import DiscoveryResult

from src.discovery.models.discovery_statistics import (

    DiscoveryStatistics,

)





def test_default_values():

    """

    Deve criar um resultado vazio.

    """



    result = DiscoveryResult()



    assert result.state == DiscoveryState.IDLE

    assert result.devices == []

    assert isinstance(result.statistics, DiscoveryStatistics)





def test_device_count():

    """

    Deve retornar a quantidade de dispositivos.

    """



    result = DiscoveryResult(

        devices=[

            DiscoveredDevice(),

            DiscoveredDevice(),

        ]

    )



    assert result.device_count() == 2





def test_is_success_false():

    """

    Deve retornar False quando a descoberta

    não foi concluída.

    """



    result = DiscoveryResult()



    assert result.is_success() is False





def test_is_success_true():

    """

    Deve retornar True quando a descoberta

    foi concluída.

    """



    result = DiscoveryResult(

        state=DiscoveryState.COMPLETED,

    )



    assert result.is_success() is True





def test_has_devices_false():

    """

    Deve retornar False quando não existem dispositivos.

    """



    result = DiscoveryResult()



    assert result.has_devices() is False





def test_has_devices_true():

    """

    Deve retornar True quando existem dispositivos.

    """



    result = DiscoveryResult(

        devices=[DiscoveredDevice()],

    )



    assert result.has_devices() is True





def test_repr():

    """

    Deve gerar representação textual da classe.

    """



    result = DiscoveryResult()



    representation = repr(result)



    assert "DiscoveryResult(" in representation

    assert "state='idle'" in representation

    assert "devices=0" in representation

    assert "statistics=DiscoveryStatistics(" in representation


