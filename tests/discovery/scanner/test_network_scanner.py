"""

Audio Copilot



Device Discovery Engine



Tests for Network Scanner.

"""



from src.discovery.enums.discovery_state import (

    DiscoveryState,

)

from src.discovery.enums.scan_mode import (

    ScanMode,

)

from src.discovery.models.discovery_result import (

    DiscoveryResult,

)

from src.discovery.scanner.network_scanner import (

    NetworkScanner,

)





def test_default_values():

    """

    Deve iniciar com valores padrão.

    """



    scanner = NetworkScanner()



    assert scanner.mode == ScanMode.MANUAL

    assert scanner.state == DiscoveryState.IDLE

    assert scanner.running is False

    assert scanner.results == []





def test_start():

    """

    Deve iniciar o processo de descoberta.

    """



    scanner = NetworkScanner()



    scanner.start()



    assert scanner.running is True

    assert scanner.state == DiscoveryState.STARTING





def test_stop():

    """

    Deve interromper o processo de descoberta.

    """



    scanner = NetworkScanner()



    scanner.start()

    scanner.stop()



    assert scanner.running is False

    assert scanner.state == DiscoveryState.IDLE





def test_scan():

    """

    Deve executar um scan e armazenar o resultado.

    """



    scanner = NetworkScanner()



    result = scanner.scan()



    assert isinstance(result, DiscoveryResult)

    assert result.state == DiscoveryState.COMPLETED

    assert scanner.state == DiscoveryState.COMPLETED

    assert scanner.result_count() == 1





def test_last_result():

    """

    Deve retornar o último resultado.

    """



    scanner = NetworkScanner()



    result = scanner.scan()



    assert scanner.last_result() is result





def test_last_result_empty():

    """

    Deve retornar None quando não houver resultados.

    """



    scanner = NetworkScanner()



    assert scanner.last_result() is None





def test_result_count():

    """

    Deve retornar a quantidade de resultados.

    """



    scanner = NetworkScanner()



    scanner.scan()

    scanner.scan()

    scanner.scan()



    assert scanner.result_count() == 3





def test_clear_results():

    """

    Deve remover todos os resultados armazenados.

    """



    scanner = NetworkScanner()



    scanner.scan()

    scanner.scan()



    assert scanner.result_count() == 2



    scanner.clear_results()



    assert scanner.result_count() == 0

    assert scanner.results == []





def test_custom_mode():

    """

    Deve permitir modo personalizado.

    """



    scanner = NetworkScanner(

        mode=ScanMode.AUTOMATIC

    )



    assert scanner.mode == ScanMode.AUTOMATIC





def test_repr():

    """

    Deve retornar a representação textual.

    """



    scanner = NetworkScanner()



    scanner.scan()



    assert (

        repr(scanner)

        == "NetworkScanner("

        "mode='manual', "

        "state='completed', "

        "running=False, "

        "results=1)"

    )


