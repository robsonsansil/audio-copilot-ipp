"""

Tests for ConnectionSession.

"""



from src.discovery.connection.connection_session import (

    ConnectionSession,

)

from src.discovery.enums.connection_state import (

    ConnectionState,

)

from src.discovery.models.connection_info import (

    ConnectionInfo,

)

from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





def test_default_values():

    """

    Deve criar uma sessão com valores padrão.

    """



    session = ConnectionSession()



    assert session.device is None

    assert (

        session.state

        == ConnectionState.DISCONNECTED

    )





def test_is_active_true():

    """

    Deve indicar que a sessão está ativa.

    """



    session = ConnectionSession(

        state=ConnectionState.CONNECTED

    )



    assert session.is_active() is True





def test_is_active_false():

    """

    Deve indicar que a sessão não está ativa.

    """



    session = ConnectionSession()



    assert session.is_active() is False





def test_endpoint():

    """

    Deve retornar o endpoint da sessão.

    """



    device = DiscoveredDevice(

        connection=ConnectionInfo(

            ip_address="192.168.0.100",

            port=80,

        )

    )



    session = ConnectionSession(

        device=device

    )



    assert session.endpoint() == "192.168.0.100:80"





def test_endpoint_without_device():

    """

    Deve retornar uma string vazia quando

    não existir dispositivo associado.

    """



    session = ConnectionSession()



    assert session.endpoint() == ""





def test_connect():

    """

    Deve alterar o estado para CONNECTED.

    """



    session = ConnectionSession()



    session.connect()



    assert (

        session.state

        == ConnectionState.CONNECTED

    )





def test_disconnect():

    """

    Deve alterar o estado para DISCONNECTED.

    """



    session = ConnectionSession(

        state=ConnectionState.CONNECTED

    )



    session.disconnect()



    assert (

        session.state

        == ConnectionState.DISCONNECTED

    )





def test_reset():

    """

    Deve restaurar os valores padrão.

    """



    device = DiscoveredDevice(

        connection=ConnectionInfo(

            ip_address="192.168.0.100",

            port=80,

        )

    )



    session = ConnectionSession(

        device=device,

        state=ConnectionState.CONNECTED,

    )



    session.reset()



    assert session.device is None

    assert (

        session.state

        == ConnectionState.DISCONNECTED

    )





def test_repr():

    """

    Deve retornar a representação textual do objeto.

    """



    device = DiscoveredDevice(

        connection=ConnectionInfo(

            ip_address="192.168.0.100",

            port=80,

        )

    )



    session = ConnectionSession(

        device=device,

        state=ConnectionState.CONNECTED,

    )



    expected = (

        "ConnectionSession("

        "endpoint='192.168.0.100:80', "

        "state='connected')"

    )



    assert repr(session) == expected


