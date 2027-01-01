"""

Audio Copilot



Device Discovery Engine



Tests for Device Registry.

"""



from src.discovery.models.connection_info import ConnectionInfo

from src.discovery.models.device_identity import DeviceIdentity

from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)

from src.discovery.registry.device_registry import (

    DeviceRegistry,

)





def create_device(

    device_id: str = "device-001",

    ip_address: str = "192.168.0.10",

) -> DiscoveredDevice:

    """

    Cria um dispositivo para os testes.

    """



    return DiscoveredDevice(

        device_id=device_id,

        identity=DeviceIdentity(

            manufacturer="Soundcraft",

            family="Ui",

            model="Ui24R",

        ),

        connection=ConnectionInfo(

            ip_address=ip_address,

            port=80,

        ),

    )





def test_default_values():

    """

    Deve iniciar com registro vazio.

    """



    registry = DeviceRegistry()



    assert registry.devices == []





def test_add():

    """

    Deve adicionar um dispositivo.

    """



    registry = DeviceRegistry()

    device = create_device()



    registry.add(device)



    assert registry.count() == 1

    assert registry.devices[0] is device





def test_remove_found():

    """

    Deve remover um dispositivo existente.

    """



    registry = DeviceRegistry()

    device = create_device()



    registry.add(device)



    assert registry.remove(device.device_id) is True

    assert registry.count() == 0





def test_remove_not_found():

    """

    Deve retornar False quando o dispositivo

    não existir.

    """



    registry = DeviceRegistry()



    assert registry.remove("invalid") is False





def test_clear():

    """

    Deve remover todos os dispositivos.

    """



    registry = DeviceRegistry()



    registry.add(create_device("1"))

    registry.add(create_device("2"))



    registry.clear()



    assert registry.count() == 0

    assert registry.is_empty() is True





def test_list_devices():

    """

    Deve retornar todos os dispositivos.

    """



    registry = DeviceRegistry()



    device1 = create_device("1")

    device2 = create_device("2")



    registry.add(device1)

    registry.add(device2)



    devices = registry.list_devices()



    assert len(devices) == 2

    assert devices[0] is device1

    assert devices[1] is device2





def test_find_by_id_found():

    """

    Deve localizar um dispositivo pelo ID.

    """



    registry = DeviceRegistry()



    device = create_device("abc")



    registry.add(device)



    assert registry.find_by_id("abc") is device





def test_find_by_id_not_found():

    """

    Deve retornar None quando o ID

    não existir.

    """



    registry = DeviceRegistry()



    assert registry.find_by_id("invalid") is None





def test_find_by_ip_found():

    """

    Deve localizar um dispositivo pelo IP.

    """



    registry = DeviceRegistry()



    device = create_device(

        ip_address="192.168.1.200",

    )



    registry.add(device)



    assert registry.find_by_ip(

        "192.168.1.200"

    ) is device





def test_find_by_ip_not_found():

    """

    Deve retornar None quando o IP

    não existir.

    """



    registry = DeviceRegistry()



    assert registry.find_by_ip(

        "10.0.0.1"

    ) is None





def test_count():

    """

    Deve retornar a quantidade de dispositivos.

    """



    registry = DeviceRegistry()



    registry.add(create_device("1"))

    registry.add(create_device("2"))

    registry.add(create_device("3"))



    assert registry.count() == 3





def test_is_empty_true():

    """

    Deve indicar registro vazio.

    """



    registry = DeviceRegistry()



    assert registry.is_empty() is True





def test_is_empty_false():

    """

    Deve indicar registro não vazio.

    """



    registry = DeviceRegistry()



    registry.add(create_device())



    assert registry.is_empty() is False





def test_repr():

    """

    Deve retornar a representação textual.

    """



    registry = DeviceRegistry()



    registry.add(create_device())



    assert (

        repr(registry)

        == "DeviceRegistry(devices=1)"

    )


