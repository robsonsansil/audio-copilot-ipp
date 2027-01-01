"""

Testes da classe base Qu Series do Plugin Oficial

Allen & Heath.

"""



from src.official_drivers.allen_heath.common.qu_base import (

    QuBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def create_console() -> QuBase:

    """

    Cria uma console Qu para testes.

    """



    return QuBase(

        console=ConsoleInfo(

            manufacturer="Allen & Heath",

            family="Qu Series",

            model="Qu-16",

            protocol="Qu",

            firmware="1.0.0",

            description="Allen & Heath Qu-16",

        )

    )





def test_should_create_qu_console():

    """

    Deve criar uma console da série Qu.

    """



    console = create_console()



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "Qu Series"

    assert console.model == "Qu-16"

    assert console.protocol == "Qu"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath Qu-16"





def test_should_return_console_info():

    """

    Deve retornar as informações da console.

    """



    console = create_console()



    info = console.console_info()



    assert isinstance(info, ConsoleInfo)

    assert info.manufacturer == "Allen & Heath"

    assert info.family == "Qu Series"

    assert info.model == "Qu-16"

    assert info.protocol == "Qu"





def test_should_support_its_model():

    """

    Deve reconhecer o próprio modelo.

    """



    console = create_console()



    assert console.supports_model("Qu-16") is True

    assert console.supports_model("Qu-32") is False





def test_should_return_identifier():

    """

    Deve retornar o identificador da console.

    """



    console = create_console()



    assert (

        console.identifier()

        == "Allen & Heath Qu Series Qu-16"

    )





def test_should_have_expected_repr():

    """

    Deve gerar a representação textual esperada.

    """



    console = create_console()



    assert repr(console) == (

        "QuBase("

        "model='Qu-16', "

        "family='Qu Series')"

    )


