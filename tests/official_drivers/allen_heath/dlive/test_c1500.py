"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Tests for dLive C1500 console.

"""



from src.official_drivers.allen_heath.dlive.c1500 import (

    C1500,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console() -> None:

    """

    Deve criar a console dLive C1500.

    """



    console = C1500()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "C1500"

    assert console.family == "dLive Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "dLive"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath dLive C1500"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade máxima de canais de entrada.

    """



    console = C1500()



    assert console.input_channels() == 128





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade máxima de canais de saída.

    """



    console = C1500()



    assert console.output_channels() == 64





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = C1500()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = C1500()



    assert (

        console.identifier()

        == "Allen & Heath dLive Series C1500"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = C1500()



    assert console.supports_model("C1500") is True

    assert console.supports_model("C2500") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = C1500()



    assert repr(console) == (

        "C1500("

        "model='C1500', "

        "inputs=128, "

        "outputs=64)"

    )


