"""

Testes da console Allen & Heath Qu-SB.

"""



from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)

from src.official_drivers.allen_heath.qu.qu_sb import (

    QuSB,

)





def test_should_create_console() -> None:

    """

    Deve criar a console Qu-SB.

    """



    console = QuSB()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "Qu-SB"

    assert console.family == "Qu Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "Qu"

    assert console.firmware == "1.0.0"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = QuSB()



    assert console.input_channels() == 32





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = QuSB()



    assert console.output_channels() == 24





def test_should_not_support_touchscreen() -> None:

    """

    Deve indicar que a console não possui touchscreen.

    """



    console = QuSB()



    assert console.supports_touchscreen() is False





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = QuSB()



    assert (

        console.identifier()

        == "Allen & Heath Qu Series Qu-SB"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = QuSB()



    assert console.supports_model("Qu-SB") is True

    assert console.supports_model("Qu-16") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = QuSB()



    assert repr(console) == (

        "QuSB("

        "model='Qu-SB', "

        "inputs=32, "

        "outputs=24)"

    )


