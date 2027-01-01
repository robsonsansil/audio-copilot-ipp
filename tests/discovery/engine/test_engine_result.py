"""

Tests for EngineResult.

"""



from src.discovery.engine.engine_result import (

    EngineResult,

)

from src.discovery.enums.discovery_state import (

    DiscoveryState,

)

from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





def test_default_values():

    """

    Deve criar o resultado com valores padrão.

    """



    result = EngineResult()



    assert result.state == DiscoveryState.IDLE

    assert result.devices == []

    assert result.successful is False





def test_device_count():

    """

    Deve retornar corretamente a quantidade de dispositivos.

    """



    result = EngineResult()



    assert result.device_count() == 0



    result.devices.append(DiscoveredDevice())

    result.devices.append(DiscoveredDevice())



    assert result.device_count() == 2





def test_has_devices_true():

    """

    Deve retornar True quando existirem dispositivos.

    """



    result = EngineResult()



    result.devices.append(DiscoveredDevice())



    assert result.has_devices() is True





def test_has_devices_false():

    """

    Deve retornar False quando não existirem dispositivos.

    """



    result = EngineResult()



    assert result.has_devices() is False





def test_is_success_true():

    """

    Deve retornar True quando a execução for bem-sucedida.

    """



    result = EngineResult(successful=True)



    assert result.is_success() is True





def test_is_success_false():

    """

    Deve retornar False quando a execução não for bem-sucedida.

    """



    result = EngineResult()



    assert result.is_success() is False





def test_reset():

    """

    Deve restaurar o resultado para o estado padrão.

    """



    result = EngineResult(

        state=DiscoveryState.COMPLETED,

        successful=True,

    )



    result.devices.append(DiscoveredDevice())



    result.reset()



    assert result.state == DiscoveryState.IDLE

    assert result.devices == []

    assert result.successful is False





def test_repr():

    """

    Deve retornar a representação textual da classe.

    """



    result = EngineResult(

        state=DiscoveryState.COMPLETED,

        successful=True,

    )



    result.devices.append(DiscoveredDevice())



    assert repr(result) == (

        "EngineResult("

        "state='completed', "

        "devices=1, "

        "successful=True)"

    )


