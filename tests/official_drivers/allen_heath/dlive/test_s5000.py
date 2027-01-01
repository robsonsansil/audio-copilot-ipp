"""

Tests for Allen & Heath dLive S5000 console.

"""



from src.official_drivers.allen_heath.dlive.s5000 import (

    S5000,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console() -> None:

    """

    Deve criar a console S5000.

    """



    console = S5000()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "S5000"

    assert console.family == "dLive Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "dLive"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath dLive S5000"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = S5000()



    assert console.input_channels() == 128





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = S5000()



    assert console.output_channels() == 64





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = S5000()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = S5000()



    assert (

        console.identifier()

        == "Allen & Heath dLive Series S5000"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = S5000()



    assert console.supports_model("S5000") is True

    assert console.supports_model("C3500") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = S5000()



    assert repr(console) == (

        "S5000("

        "model='S5000', "

        "inputs=128, "

        "outputs=64)"

    )


