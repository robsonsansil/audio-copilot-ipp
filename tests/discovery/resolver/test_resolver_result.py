"""

Audio Copilot



Device Discovery Engine



Tests for driver resolver result.

"""



from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)

from src.discovery.resolver.resolver_result import (

    ResolverResult,

)





def test_default_values():

    """

    Deve criar um resultado com valores padrão.

    """



    result = ResolverResult()



    assert result.device is None

    assert result.driver_name == ""

    assert result.compatible is False





def test_has_driver_true():

    """

    Deve retornar True quando existir driver.

    """



    result = ResolverResult(

        driver_name="Soundcraft Ui24R Driver"

    )



    assert result.has_driver() is True





def test_has_driver_false():

    """

    Deve retornar False quando não existir driver.

    """



    result = ResolverResult()



    assert result.has_driver() is False





def test_is_compatible_true():

    """

    Deve retornar True quando o driver for compatível.

    """



    result = ResolverResult(

        compatible=True

    )



    assert result.is_compatible() is True





def test_is_compatible_false():

    """

    Deve retornar False quando o driver não for compatível.

    """



    result = ResolverResult()



    assert result.is_compatible() is False





def test_reset():

    """

    Deve restaurar os valores padrão.

    """



    device = DiscoveredDevice()



    result = ResolverResult(

        device=device,

        driver_name="Behringer X32 Driver",

        compatible=True,

    )



    result.reset()



    assert result.device is None

    assert result.driver_name == ""

    assert result.compatible is False





def test_repr():

    """

    Deve retornar a representação textual da classe.

    """



    result = ResolverResult(

        driver_name="Midas M32 Driver",

        compatible=True,

    )



    expected = (

        "ResolverResult("

        "driver_name='Midas M32 Driver', "

        "compatible=True)"

    )



    assert repr(result) == expected


