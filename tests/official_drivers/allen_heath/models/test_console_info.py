"""

Testes do modelo ConsoleInfo do Plugin Oficial Allen & Heath.

"""



from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def test_should_create_console_info():

    """

    Deve criar uma ConsoleInfo corretamente.

    """



    console = ConsoleInfo(

        manufacturer="Allen & Heath",

        family="CQ Series",

        model="CQ-12T",

        protocol="TCP/IP",

        firmware="1.0.0",

        description="Compact Digital Mixer",

    )



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "CQ Series"

    assert console.model == "CQ-12T"

    assert console.protocol == "TCP/IP"

    assert console.firmware == "1.0.0"

    assert console.description == "Compact Digital Mixer"





def test_should_return_identifier():

    """

    Deve retornar o identificador amigável da console.

    """



    console = ConsoleInfo(

        manufacturer="Allen & Heath",

        family="CQ Series",

        model="CQ-12T",

        protocol="TCP/IP",

    )



    assert (

        console.identifier()

        == "Allen & Heath CQ Series CQ-12T"

    )





def test_should_allow_empty_optional_fields():

    """

    Deve permitir firmware e descrição vazios.

    """



    console = ConsoleInfo(

        manufacturer="Allen & Heath",

        family="SQ Series",

        model="SQ-5",

        protocol="TCP/IP",

    )



    assert console.firmware == ""

    assert console.description == ""





def test_should_be_immutable():

    """

    Deve ser imutável.

    """



    console = ConsoleInfo(

        manufacturer="Allen & Heath",

        family="Qu Series",

        model="Qu-16",

        protocol="TCP/IP",

    )



    try:

        console.model = "Qu-24"

        immutable = False

    except Exception:

        immutable = True



    assert immutable is True





def test_should_have_expected_repr():

    """

    Deve gerar a representação textual esperada.

    """



    console = ConsoleInfo(

        manufacturer="Allen & Heath",

        family="dLive Series",

        model="S7000",

        protocol="TCP/IP",

    )



    assert repr(console) == (

        "ConsoleInfo("

        "manufacturer='Allen & Heath', "

        "family='dLive Series', "

        "model='S7000')"

    )


