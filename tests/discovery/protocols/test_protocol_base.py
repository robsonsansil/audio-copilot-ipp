"""

Audio Copilot



Device Discovery Engine



Tests for Discovery Protocol Base.

"""



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.models.discovery_result import (

    DiscoveryResult,

)

from src.discovery.protocols.protocol_base import (

    ProtocolBase,

)





def test_default_values():

    """

    Deve iniciar com os valores padrão.

    """



    protocol = ProtocolBase()



    assert protocol.protocol == ProtocolType.MANUAL

    assert protocol.enabled is True





def test_protocol_name():

    """

    Deve retornar o nome do protocolo.

    """



    protocol = ProtocolBase()



    assert protocol.protocol_name() == "manual"





def test_is_enabled_true():

    """

    Deve indicar protocolo habilitado.

    """



    protocol = ProtocolBase()



    assert protocol.is_enabled() is True





def test_disable():

    """

    Deve desabilitar o protocolo.

    """



    protocol = ProtocolBase()



    protocol.disable()



    assert protocol.enabled is False

    assert protocol.is_enabled() is False





def test_enable():

    """

    Deve habilitar novamente o protocolo.

    """



    protocol = ProtocolBase()



    protocol.disable()

    protocol.enable()



    assert protocol.enabled is True

    assert protocol.is_enabled() is True





def test_custom_protocol():

    """

    Deve permitir protocolo personalizado.

    """



    protocol = ProtocolBase(

        protocol=ProtocolType.UDP_BROADCAST,

    )



    assert protocol.protocol == ProtocolType.UDP_BROADCAST

    assert protocol.protocol_name() == "udp_broadcast"





def test_discover():

    """

    Deve retornar um DiscoveryResult.

    """



    protocol = ProtocolBase()



    result = protocol.discover()



    assert isinstance(result, DiscoveryResult)





def test_repr():

    """

    Deve retornar a representação textual.

    """



    protocol = ProtocolBase()



    assert (

        repr(protocol)

        == "ProtocolBase(protocol='manual', enabled=True)"

    )


