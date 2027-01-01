"""

Testes da console Allen & Heath CQ-12T.

"""



from src.official_drivers.allen_heath.cq.cq_12t import (

    CQ12T,

)

from src.official_drivers.allen_heath.common.cq_base import (

    CQBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console():

    """

    Deve criar a console CQ-12T.

    """



    console = CQ12T()



    assert isinstance(console, CQ12T)

    assert isinstance(console, CQBase)

    assert isinstance(console.console, ConsoleInfo)



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "CQ Series"

    assert console.model == "CQ-12T"

    assert console.protocol == "CQ"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath CQ-12T"





def test_should_return_input_channels():

    """

    Deve retornar a quantidade de canais de entrada.

    """



    console = CQ12T()



    assert console.input_channels() == 12





def test_should_return_output_channels():

    """

    Deve retornar a quantidade de canais de saída.

    """



    console = CQ12T()



    assert console.output_channels() == 8





def test_should_support_touchscreen():

    """

    Deve indicar suporte à tela touchscreen.

    """



    console = CQ12T()



    assert console.supports_touchscreen() is True





def test_should_return_console_identifier():

    """

    Deve retornar o identificador da console.

    """



    console = CQ12T()



    assert (

        console.identifier()

        == "Allen & Heath CQ Series CQ-12T"

    )





def test_should_support_its_model():

    """

    Deve reconhecer o próprio modelo.

    """



    console = CQ12T()



    assert console.supports_model("CQ-12T") is True

    assert console.supports_model("CQ-18T") is False





def test_should_have_expected_repr():

    """

    Deve gerar a representação textual esperada.

    """



    console = CQ12T()



    assert repr(console) == (

        "CQ12T("

        "model='CQ-12T', "

        "inputs=12, "

        "outputs=8)"

    )


