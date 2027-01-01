"""

Testes da console Allen & Heath CQ-20B.

"""



from src.official_drivers.allen_heath.cq.cq_20b import (

    CQ20B,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console() -> None:

    """

    Deve criar a console CQ-20B.

    """



    console = CQ20B()



    assert isinstance(console.console, ConsoleInfo)

    assert console.model == "CQ-20B"

    assert console.family == "CQ Series"

    assert console.manufacturer == "Allen & Heath"

    assert console.protocol == "CQ"

    assert console.firmware == "1.0.0"





def test_should_return_input_channels() -> None:

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = CQ20B()



    assert console.input_channels() == 20





def test_should_return_output_channels() -> None:

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = CQ20B()



    assert console.output_channels() == 8





def test_should_not_support_touchscreen() -> None:

    """

    Deve indicar que não possui touchscreen integrado.

    """



    console = CQ20B()



    assert console.supports_touchscreen() is False





def test_should_return_console_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = CQ20B()



    assert (

        console.identifier()

        == "Allen & Heath CQ Series CQ-20B"

    )





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = CQ20B()



    assert console.supports_model("CQ-20B") is True

    assert console.supports_model("CQ-12T") is False





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = CQ20B()



    assert repr(console) == (

        "CQ20B("

        "model='CQ-20B', "

        "inputs=20, "

        "outputs=8)"

    )


