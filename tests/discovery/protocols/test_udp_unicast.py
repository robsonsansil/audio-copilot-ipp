"""

Audio Copilot



Device Discovery Engine



Tests for UDP Unicast discovery protocol.

"""



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.udp_unicast import (

    UDPUnicastProtocol,

)





def test_default_values():

    """

    Deve iniciar com os valores padrão.

    """



    protocol = UDPUnicastProtocol()



    assert protocol.protocol == ProtocolType.UDP_UNICAST

    assert protocol.enabled is True





def test_protocol_name():

    """

    Deve retornar o nome do protocolo.

    """



    protocol = UDPUnicastProtocol()



    assert protocol.protocol_name() == "udp_unicast"





def test_supports_unicast():

    """

    Deve indicar suporte a Unicast.

    """



    protocol = UDPUnicastProtocol()



    assert protocol.supports_unicast() is True





def test_supports_broadcast():

    """

    Deve indicar que não suporta Broadcast.

    """



    protocol = UDPUnicastProtocol()



    assert protocol.supports_broadcast() is False





def test_supports_multicast():

    """

    Deve indicar que não suporta Multicast.

    """



    protocol = UDPUnicastProtocol()



    assert protocol.supports_multicast() is False





def test_disable():

    """

    Deve desabilitar o protocolo.

    """



    protocol = UDPUnicastProtocol()



    protocol.disable()



    assert protocol.enabled is False

    assert protocol.is_enabled() is False





def test_enable():

    """

    Deve habilitar novamente o protocolo.

    """



    protocol = UDPUnicastProtocol()



    protocol.disable()

    protocol.enable()



    assert protocol.enabled is True

    assert protocol.is_enabled() is True





def test_repr():

    """

    Deve retornar a representação textual.

    """



    protocol = UDPUnicastProtocol()



    assert (

        repr(protocol)

        == "UDPUnicastProtocol("

        "protocol='udp_unicast', "

        "enabled=True)"

    )


