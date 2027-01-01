"""

Tests for ConnectionManager.

"""



from src.discovery.connection.connection_manager import (

    ConnectionManager,

)

from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





def test_default_values() -> None:

    """

    Deve criar o gerenciador com os valores padrão.

    """



    manager = ConnectionManager()



    assert manager.connected is False





def test_connect_returns_false() -> None:

    """

    A implementação inicial não estabelece conexões.

    """



    manager = ConnectionManager()

    device = DiscoveredDevice()



    result = manager.connect(device)



    assert result is False

    assert manager.connected is False





def test_disconnect() -> None:

    """

    Deve encerrar a conexão atual.

    """



    manager = ConnectionManager()



    manager.connected = True



    manager.disconnect()



    assert manager.connected is False





def test_is_connected_false() -> None:

    """

    Deve indicar que não existe conexão ativa.

    """



    manager = ConnectionManager()



    assert manager.is_connected() is False





def test_reset() -> None:

    """

    Deve reiniciar o estado do Connection Manager.

    """



    manager = ConnectionManager()



    manager.connected = True



    manager.reset()



    assert manager.connected is False





def test_repr() -> None:

    """

    Deve retornar uma representação textual válida.

    """



    manager = ConnectionManager()



    assert repr(manager) == "ConnectionManager(connected=False)"


