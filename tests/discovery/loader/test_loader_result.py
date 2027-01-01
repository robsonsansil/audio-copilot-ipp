"""

Tests for LoaderResult.

"""



from src.discovery.loader.loader_result import LoaderResult





def test_default_values():

    """

    Deve criar um resultado com valores padrão.

    """



    result = LoaderResult()



    assert result.driver_name == ""

    assert result.loaded is False

    assert result.message == ""





def test_has_driver_true():

    """

    Deve indicar que existe um driver informado.

    """



    result = LoaderResult(

        driver_name="Soundcraft Ui24R"

    )



    assert result.has_driver() is True





def test_has_driver_false():

    """

    Deve indicar que nenhum driver foi informado.

    """



    result = LoaderResult()



    assert result.has_driver() is False





def test_is_loaded_true():

    """

    Deve indicar que o driver foi carregado.

    """



    result = LoaderResult(

        loaded=True

    )



    assert result.is_loaded() is True





def test_is_loaded_false():

    """

    Deve indicar que o driver não foi carregado.

    """



    result = LoaderResult()



    assert result.is_loaded() is False





def test_reset():

    """

    Deve restaurar os valores padrão.

    """



    result = LoaderResult(

        driver_name="Soundcraft Ui24R",

        loaded=True,

        message="Driver carregado."

    )



    result.reset()



    assert result.driver_name == ""

    assert result.loaded is False

    assert result.message == ""





def test_repr():

    """

    Deve retornar a representação textual do objeto.

    """



    result = LoaderResult(

        driver_name="Soundcraft Ui24R",

        loaded=True,

        message="Driver carregado."

    )



    expected = (

        "LoaderResult("

        "driver_name='Soundcraft Ui24R', "

        "loaded=True, "

        "message='Driver carregado.')"

    )



    assert repr(result) == expected


