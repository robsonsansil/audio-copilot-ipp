"""

Audio Copilot



Device Discovery Engine



Tests for mDNS discovery protocol.

"""



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.mdns import (

    MDNSProtocol,

)





def test_default_values():

    """

    Deve iniciar com os valores padrão.

    """



    protocol = MDNSProtocol()



    assert protocol.protocol == ProtocolType.MDNS

    assert protocol.enabled is True





def test_protocol_name():

    """

    Deve retornar o nome do protocolo.

    """



    protocol = MDNSProtocol()



    assert protocol.protocol_name() == "mdns"





def test_supports_mdns():

    """

    Deve indicar suporte a mDNS.

    """



    protocol = MDNSProtocol()



    assert protocol.supports_mdns() is True





def test_supports_multicast():

    """

    Deve indicar suporte a Multicast.

    """



    protocol = MDNSProtocol()



    assert protocol.supports_multicast() is True





def test_supports_broadcast():

    """

    Deve indicar que não suporta Broadcast.

    """



    protocol = MDNSProtocol()



    assert protocol.supports_broadcast() is False





def test_supports_unicast():

    """

    Deve indicar que não suporta Unicast.

    """



    protocol = MDNSProtocol()



    assert protocol.supports_unicast() is False





def test_disable():

    """

    Deve desabilitar o protocolo.

    """



    protocol = MDNSProtocol()



    protocol.disable()



    assert protocol.enabled is False

    assert protocol.is_enabled() is False





def test_enable():

    """

    Deve habilitar novamente o protocolo.

    """



    protocol = MDNSProtocol()



    protocol.disable()

    protocol.enable()



    assert protocol.enabled is True

    assert protocol.is_enabled() is True





def test_repr():

    """

    Deve retornar a representação textual.

    """



    protocol = MDNSProtocol()



    assert (

        repr(protocol)

        == "MDNSProtocol("

        "protocol='mdns', "

        "enabled=True)"

    )


