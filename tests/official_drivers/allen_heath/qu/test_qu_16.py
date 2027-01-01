"""

Testes da console Allen & Heath Qu-16.

"""



from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)

from src.official_drivers.allen_heath.qu.qu_16 import (

    Qu16,

)





def test_should_create_console() -> None:

    """

    Deve criar a console Qu-16.

    """



    console = Qu16()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "Qu-16"

    assert console.family == "Qu Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "Qu"

    assert console.firmware == "1.0.0"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = Qu16()



    assert console.input_channels() == 16





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = Qu16()



    assert console.output_channels() == 12





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = Qu16()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = Qu16()



    assert (

        console.identifier()

        == "Allen & Heath Qu Series Qu-16"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = Qu16()



    assert console.supports_model("Qu-16") is True

    assert console.supports_model("Qu-24") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = Qu16()



    assert repr(console) == (

        "Qu16("

        "model='Qu-16', "

        "inputs=16, "

        "outputs=12)"

    )


