"""

Testes da console Allen & Heath Qu-24.

"""



from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)

from src.official_drivers.allen_heath.qu.qu_24 import (

    Qu24,

)





def test_should_create_console() -> None:

    """

    Deve criar a console Qu-24.

    """



    console = Qu24()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "Qu-24"

    assert console.family == "Qu Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "Qu"

    assert console.firmware == "1.0.0"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = Qu24()



    assert console.input_channels() == 24





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = Qu24()



    assert console.output_channels() == 20





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = Qu24()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = Qu24()



    assert (

        console.identifier()

        == "Allen & Heath Qu Series Qu-24"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = Qu24()



    assert console.supports_model("Qu-24") is True

    assert console.supports_model("Qu-16") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = Qu24()



    assert repr(console) == (

        "Qu24("

        "model='Qu-24', "

        "inputs=24, "

        "outputs=20)"

    )


