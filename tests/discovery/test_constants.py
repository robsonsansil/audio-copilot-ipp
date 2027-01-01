"""

Audio Copilot



Device Discovery Engine



Constants tests.

"""



from src.discovery.constants import (

    DEFAULT_BUFFER_SIZE,

    DEFAULT_DISCOVERY_PORT,

    DEFAULT_ENCODING,

    DEFAULT_HEARTBEAT_INTERVAL,

    DEFAULT_MAX_RECONNECT_ATTEMPTS,

    DEFAULT_RECONNECT_INTERVAL,

    DEFAULT_SCAN_INTERVAL,

    DEFAULT_SCAN_TIMEOUT,

    MANUFACTURER,

    MODULE_NAME,

    MODULE_VERSION,

    SUPPORTED_PROTOCOLS,

    SUPPORTED_SCAN_MODES,

)





def test_manufacturer() -> None:

    """

    Deve possuir o fabricante correto.

    """



    assert MANUFACTURER == "Audio Copilot"





def test_module_name() -> None:

    """

    Deve possuir o nome correto do módulo.

    """



    assert MODULE_NAME == "Device Discovery Engine"





def test_module_version() -> None:

    """

    Deve possuir a versão correta.

    """



    assert MODULE_VERSION == "1.0.0"





def test_default_scan_timeout() -> None:

    """

    Deve possuir timeout padrão válido.

    """



    assert DEFAULT_SCAN_TIMEOUT == 5.0





def test_default_discovery_port() -> None:

    """

    Deve possuir porta padrão válida.

    """



    assert DEFAULT_DISCOVERY_PORT == 0





def test_default_heartbeat_interval() -> None:

    """

    Deve possuir intervalo de heartbeat válido.

    """



    assert DEFAULT_HEARTBEAT_INTERVAL == 5.0





def test_default_reconnect_interval() -> None:

    """

    Deve possuir intervalo de reconexão válido.

    """



    assert DEFAULT_RECONNECT_INTERVAL == 10.0





def test_default_max_reconnect_attempts() -> None:

    """

    Deve possuir quantidade de tentativas válida.

    """



    assert DEFAULT_MAX_RECONNECT_ATTEMPTS == 3





def test_default_scan_interval() -> None:

    """

    Deve possuir intervalo de scan válido.

    """



    assert DEFAULT_SCAN_INTERVAL == 30.0





def test_default_buffer_size() -> None:

    """

    Deve possuir tamanho de buffer válido.

    """



    assert DEFAULT_BUFFER_SIZE == 4096





def test_default_encoding() -> None:

    """

    Deve possuir encoding padrão.

    """



    assert DEFAULT_ENCODING == "utf-8"





def test_supported_protocols() -> None:

    """

    Deve possuir protocolos suportados.

    """



    assert SUPPORTED_PROTOCOLS == (

        "UDP Broadcast",

        "UDP Unicast",

        "Multicast",

        "mDNS",

        "SSDP",

        "Manual",

    )





def test_supported_protocols_length() -> None:

    """

    Deve possuir seis protocolos.

    """



    assert len(SUPPORTED_PROTOCOLS) == 6





def test_supported_scan_modes() -> None:

    """

    Deve possuir modos de scan suportados.

    """



    assert SUPPORTED_SCAN_MODES == (

        "manual",

        "automatic",

        "periodic",

        "on_demand",

    )





def test_supported_scan_modes_length() -> None:

    """

    Deve possuir quatro modos de scan.

    """



    assert len(SUPPORTED_SCAN_MODES) == 4


