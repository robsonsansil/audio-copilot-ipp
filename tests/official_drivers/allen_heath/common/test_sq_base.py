"""

Testes da classe base SQ Series do Plugin Oficial

Allen & Heath.

"""



from src.official_drivers.allen_heath.common.sq_base import (

    SQBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def create_console() -> SQBase:

    """

    Cria uma console SQ para testes.

    """



    return SQBase(

        console=ConsoleInfo(

            manufacturer="Allen & Heath",

            family="SQ Series",

            model="SQ-5",

            protocol="SQ",

            firmware="1.0.0",

            description="Allen & Heath SQ-5",

        )

    )





def test_should_create_sq_console():

    """

    Deve criar uma console da série SQ.

    """



    console = create_console()



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "SQ Series"

    assert console.model == "SQ-5"

    assert console.protocol == "SQ"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath SQ-5"





def test_should_return_console_info():

    """

    Deve retornar as informações da console.

    """



    console = create_console()



    info = console.console_info()



    assert isinstance(info, ConsoleInfo)

    assert info.manufacturer == "Allen & Heath"

    assert info.family == "SQ Series"

    assert info.model == "SQ-5"

    assert info.protocol == "SQ"





def test_should_support_its_model():

    """

    Deve reconhecer o próprio modelo.

    """



    console = create_console()



    assert console.supports_model("SQ-5") is True

    assert console.supports_model("SQ-7") is False





def test_should_return_identifier():

    """

    Deve retornar o identificador da console.

    """



    console = create_console()



    assert (

        console.identifier()

        == "Allen & Heath SQ Series SQ-5"

    )





def test_should_have_expected_repr():

    """

    Deve gerar a representação textual esperada.

    """



    console = create_console()



    assert repr(console) == (

        "SQBase("

        "model='SQ-5', "

        "family='SQ Series')"

    )


