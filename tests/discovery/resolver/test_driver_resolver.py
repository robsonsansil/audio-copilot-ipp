"""

Tests for DriverResolver.

"""



from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)

from src.discovery.resolver.driver_resolver import (

    DriverResolver,

)





def test_default_values() -> None:

    """

    Deve criar o resolver com os valores padrão.

    """



    resolver = DriverResolver()



    assert resolver.resolved is False





def test_resolve_returns_none() -> None:

    """

    A implementação inicial não resolve drivers.

    """



    resolver = DriverResolver()

    device = DiscoveredDevice()



    result = resolver.resolve(device)



    assert result is None

    assert resolver.resolved is False





def test_is_resolved_false() -> None:

    """

    Deve indicar que nenhum driver foi resolvido.

    """



    resolver = DriverResolver()



    assert resolver.is_resolved() is False





def test_reset() -> None:

    """

    Deve reiniciar o estado do resolver.

    """



    resolver = DriverResolver()



    resolver.resolved = True



    resolver.reset()



    assert resolver.resolved is False





def test_repr() -> None:

    """

    Deve retornar uma representação textual válida.

    """



    resolver = DriverResolver()



    assert repr(resolver) == "DriverResolver(resolved=False)"


