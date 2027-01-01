"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Tests for Avantis Solo console.

"""



from src.official_drivers.allen_heath.avantis.avantis_solo import (

    AvantisSolo,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console() -> None:

    """

    Deve criar a console Avantis Solo.

    """



    console = AvantisSolo()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "Avantis Solo"

    assert console.family == "Avantis Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "Avantis"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath Avantis Solo"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = AvantisSolo()



    assert console.input_channels() == 64





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = AvantisSolo()



    assert console.output_channels() == 42





def test_should_support_touchscreen() -> None:

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = AvantisSolo()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = AvantisSolo()



    assert (

        console.identifier()

        == "Allen & Heath Avantis Series Avantis Solo"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = AvantisSolo()



    assert console.supports_model("Avantis Solo") is True

    assert console.supports_model("Avantis") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = AvantisSolo()



    assert repr(console) == (

        "AvantisSolo("

        "model='Avantis Solo', "

        "inputs=64, "

        "outputs=42)"

    )


