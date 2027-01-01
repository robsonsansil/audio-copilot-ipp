"""

Tests for DriverLoader.

"""



from src.discovery.loader.driver_loader import (

    DriverLoader,

)





def test_default_values() -> None:

    """

    Deve criar o carregador com os valores padrão.

    """



    loader = DriverLoader()



    assert loader.loaded is False





def test_load_returns_false() -> None:

    """

    A implementação inicial não carrega drivers.

    """



    loader = DriverLoader()



    result = loader.load("soundcraft_ui24r")



    assert result is False

    assert loader.loaded is False





def test_unload() -> None:

    """

    Deve descarregar o driver.

    """



    loader = DriverLoader()



    loader.loaded = True



    loader.unload()



    assert loader.loaded is False





def test_is_loaded_false() -> None:

    """

    Deve indicar que nenhum driver está carregado.

    """



    loader = DriverLoader()



    assert loader.is_loaded() is False





def test_reset() -> None:

    """

    Deve reiniciar o estado do carregador.

    """



    loader = DriverLoader()



    loader.loaded = True



    loader.reset()



    assert loader.loaded is False





def test_repr() -> None:

    """

    Deve retornar uma representação textual válida.

    """



    loader = DriverLoader()



    assert repr(loader) == "DriverLoader(loaded=False)"


