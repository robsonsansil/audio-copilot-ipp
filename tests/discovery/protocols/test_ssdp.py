"""

Audio Copilot



Device Discovery Engine



Tests for SSDP discovery protocol.

"""



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.ssdp import (

    SSDPProtocol,

)





def test_default_values():

    """

    Deve iniciar com os valores padrão.

    """



    protocol = SSDPProtocol()



    assert protocol.protocol == ProtocolType.SSDP

    assert protocol.enabled is True





def test_protocol_name():

    """

    Deve retornar o nome do protocolo.

    """



    protocol = SSDPProtocol()



    assert protocol.protocol_name() == "ssdp"





def test_supports_ssdp():

    """

    Deve indicar suporte a SSDP.

    """



    protocol = SSDPProtocol()



    assert protocol.supports_ssdp() is True





def test_supports_multicast():

    """

    Deve indicar suporte a Multicast.

    """



    protocol = SSDPProtocol()



    assert protocol.supports_multicast() is True





def test_supports_broadcast():

    """

    Deve indicar que não suporta Broadcast.

    """



    protocol = SSDPProtocol()



    assert protocol.supports_broadcast() is False





def test_supports_unicast():

    """

    Deve indicar que não suporta Unicast.

    """



    protocol = SSDPProtocol()



    assert protocol.supports_unicast() is False





def test_disable():

    """

    Deve desabilitar o protocolo.

    """



    protocol = SSDPProtocol()



    protocol.disable()



    assert protocol.enabled is False

    assert protocol.is_enabled() is False





def test_enable():

    """

    Deve habilitar novamente o protocolo.

    """



    protocol = SSDPProtocol()



    protocol.disable()

    protocol.enable()



    assert protocol.enabled is True

    assert protocol.is_enabled() is True





def test_repr():

    """

    Deve retornar a representação textual.

    """



    protocol = SSDPProtocol()



    assert (

        repr(protocol)

        == "SSDPProtocol("

        "protocol='ssdp', "

        "enabled=True)"

    )


