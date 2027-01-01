"""

Audio Copilot



Device Discovery Engine



Tests for UDP Broadcast discovery protocol.

"""



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.udp_broadcast import (

    UDPBroadcastProtocol,

)





def test_default_values():

    """

    Deve iniciar com os valores padrão.

    """



    protocol = UDPBroadcastProtocol()



    assert protocol.protocol == ProtocolType.UDP_BROADCAST

    assert protocol.enabled is True





def test_protocol_name():

    """

    Deve retornar o nome do protocolo.

    """



    protocol = UDPBroadcastProtocol()



    assert protocol.protocol_name() == "udp_broadcast"





def test_supports_broadcast():

    """

    Deve indicar suporte a Broadcast.

    """



    protocol = UDPBroadcastProtocol()



    assert protocol.supports_broadcast() is True





def test_supports_multicast():

    """

    Deve indicar que não suporta Multicast.

    """



    protocol = UDPBroadcastProtocol()



    assert protocol.supports_multicast() is False





def test_supports_unicast():

    """

    Deve indicar que não suporta Unicast.

    """



    protocol = UDPBroadcastProtocol()



    assert protocol.supports_unicast() is False





def test_disable():

    """

    Deve desabilitar o protocolo.

    """



    protocol = UDPBroadcastProtocol()



    protocol.disable()



    assert protocol.enabled is False

    assert protocol.is_enabled() is False





def test_enable():

    """

    Deve habilitar novamente o protocolo.

    """



    protocol = UDPBroadcastProtocol()



    protocol.disable()

    protocol.enable()



    assert protocol.enabled is True

    assert protocol.is_enabled() is True





def test_repr():

    """

    Deve retornar a representação textual.

    """



    protocol = UDPBroadcastProtocol()



    assert (

        repr(protocol)

        == "UDPBroadcastProtocol("

        "protocol='udp_broadcast', "

        "enabled=True)"

    )


