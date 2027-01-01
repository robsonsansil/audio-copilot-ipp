"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Tests for dLive C2500 console.

"""



from src.official_drivers.allen_heath.dlive.c2500 import (

    C2500,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console() -> None:

    """

    Deve criar a console dLive C2500.

    """



    console = C2500()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "C2500"

    assert console.family == "dLive Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "dLive"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath dLive C2500"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade máxima de canais de entrada.

    """



    console = C2500()



    assert console.input_channels() == 128





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade máxima de canais de saída.

    """



    console = C2500()



    assert console.output_channels() == 64





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = C2500()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = C2500()



    assert (

        console.identifier()

        == "Allen & Heath dLive Series C2500"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = C2500()



    assert console.supports_model("C2500") is True

    assert console.supports_model("C3500") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = C2500()



    assert repr(console) == (

        "C2500("

        "model='C2500', "

        "inputs=128, "

        "outputs=64)"

    )


