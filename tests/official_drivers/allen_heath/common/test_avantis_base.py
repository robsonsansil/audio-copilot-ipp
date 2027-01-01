"""

Testes da classe base Avantis Series do Plugin Oficial

Allen & Heath.

"""



from src.official_drivers.allen_heath.common.avantis_base import (

    AvantisBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def create_console() -> AvantisBase:

    """

    Cria uma console Avantis para testes.

    """



    return AvantisBase(

        console=ConsoleInfo(

            manufacturer="Allen & Heath",

            family="Avantis Series",

            model="Avantis",

            protocol="Avantis",

            firmware="1.0.0",

            description="Allen & Heath Avantis",

        )

    )





def test_should_create_avantis_console():

    """

    Deve criar uma console da série Avantis.

    """



    console = create_console()



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "Avantis Series"

    assert console.model == "Avantis"

    assert console.protocol == "Avantis"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath Avantis"





def test_should_return_console_info():

    """

    Deve retornar as informações da console.

    """



    console = create_console()



    info = console.console_info()



    assert isinstance(info, ConsoleInfo)

    assert info.manufacturer == "Allen & Heath"

    assert info.family == "Avantis Series"

    assert info.model == "Avantis"

    assert info.protocol == "Avantis"





def test_should_support_its_model():

    """

    Deve reconhecer o próprio modelo.

    """



    console = create_console()



    assert console.supports_model("Avantis") is True

    assert console.supports_model("Avantis Solo") is False





def test_should_return_identifier():

    """

    Deve retornar o identificador da console.

    """



    console = create_console()



    assert (

        console.identifier()

        == "Allen & Heath Avantis Series Avantis"

    )





def test_should_have_expected_repr():

    """

    Deve gerar a representação textual esperada.

    """



    console = create_console()



    assert repr(console) == (

        "AvantisBase("

        "model='Avantis', "

        "family='Avantis Series')"

    )


