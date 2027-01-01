"""

Audio Copilot



Device Discovery Engine



Tests for Manual discovery protocol.

"""



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.protocols.manual import (

    ManualProtocol,

)





def test_default_values():

    """

    Deve iniciar com os valores padrão.

    """



    protocol = ManualProtocol()



    assert protocol.protocol == ProtocolType.MANUAL

    assert protocol.enabled is True





def test_protocol_name():

    """

    Deve retornar o nome do protocolo.

    """



    protocol = ManualProtocol()



    assert protocol.protocol_name() == "manual"





def test_supports_manual_registration():

    """

    Deve indicar suporte ao cadastro manual.

    """



    protocol = ManualProtocol()



    assert protocol.supports_manual_registration() is True





def test_supports_broadcast():

    """

    Deve indicar que não suporta Broadcast.

    """



    protocol = ManualProtocol()



    assert protocol.supports_broadcast() is False





def test_supports_multicast():

    """

    Deve indicar que não suporta Multicast.

    """



    protocol = ManualProtocol()



    assert protocol.supports_multicast() is False





def test_supports_unicast():

    """

    Deve indicar que não suporta Unicast.

    """



    protocol = ManualProtocol()



    assert protocol.supports_unicast() is False





def test_disable():

    """

    Deve desabilitar o protocolo.

    """



    protocol = ManualProtocol()



    protocol.disable()



    assert protocol.enabled is False

    assert protocol.is_enabled() is False





def test_enable():

    """

    Deve habilitar novamente o protocolo.

    """



    protocol = ManualProtocol()



    protocol.disable()

    protocol.enable()



    assert protocol.enabled is True

    assert protocol.is_enabled() is True





def test_repr():

    """

    Deve retornar a representação textual.

    """



    protocol = ManualProtocol()



    assert (

        repr(protocol)

        == "ManualProtocol("

        "protocol='manual', "

        "enabled=True)"

    )


