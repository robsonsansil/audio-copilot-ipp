"""

Tests for Allen & Heath dLive S7000 console.

"""



from src.official_drivers.allen_heath.dlive.s7000 import (

    S7000,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console() -> None:

    """

    Deve criar a console S7000.

    """



    console = S7000()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "S7000"

    assert console.family == "dLive Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "dLive"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath dLive S7000"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = S7000()



    assert console.input_channels() == 128





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = S7000()



    assert console.output_channels() == 64





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = S7000()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = S7000()



    assert (

        console.identifier()

        == "Allen & Heath dLive Series S7000"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = S7000()



    assert console.supports_model("S7000") is True

    assert console.supports_model("S5000") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = S7000()



    assert repr(console) == (

        "S7000("

        "model='S7000', "

        "inputs=128, "

        "outputs=64)"

    )


