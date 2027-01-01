"""

Testes da classe base dLive do Plugin Oficial

Allen & Heath.

"""



from src.official_drivers.allen_heath.common.dlive_base import (

    DLiveBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def create_console() -> DLiveBase:

    """

    Cria uma console dLive para testes.

    """



    return DLiveBase(

        console=ConsoleInfo(

            manufacturer="Allen & Heath",

            family="dLive Series",

            model="C1500",

            protocol="dLive",

            firmware="1.0.0",

            description="Allen & Heath dLive C1500",

        )

    )





def test_should_create_dlive_console():

    """

    Deve criar uma console da família dLive.

    """



    console = create_console()



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "dLive Series"

    assert console.model == "C1500"

    assert console.protocol == "dLive"

    assert console.firmware == "1.0.0"

    assert (

        console.description

        == "Allen & Heath dLive C1500"

    )





def test_should_return_console_info():

    """

    Deve retornar as informações da console.

    """



    console = create_console()



    info = console.console_info()



    assert isinstance(info, ConsoleInfo)

    assert info.manufacturer == "Allen & Heath"

    assert info.family == "dLive Series"

    assert info.model == "C1500"

    assert info.protocol == "dLive"





def test_should_support_its_model():

    """

    Deve reconhecer o próprio modelo.

    """



    console = create_console()



    assert console.supports_model("C1500") is True

    assert console.supports_model("S7000") is False





def test_should_return_identifier():

    """

    Deve retornar o identificador amigável.

    """



    console = create_console()



    assert (

        console.identifier()

        == "Allen & Heath dLive Series C1500"

    )





def test_should_return_console_name():

    """

    Deve retornar o nome amigável da console.

    """



    console = create_console()



    assert (

        console.console_name()

        == "Allen & Heath C1500"

    )





def test_should_support_scene_management():

    """

    Deve suportar gerenciamento de cenas.

    """



    console = create_console()



    assert console.supports_scene_management() is True





def test_should_support_multitrack_recording():

    """

    Deve suportar gravação multipista.

    """



    console = create_console()



    assert console.supports_multitrack_recording() is True





def test_should_support_network_audio():

    """

    Deve suportar áudio em rede.

    """



    console = create_console()



    assert console.supports_network_audio() is True





def test_should_have_expected_repr():

    """

    Deve gerar a representação textual esperada.

    """



    console = create_console()



    assert repr(console) == (

        "DLiveBase("

        "model='C1500', "

        "firmware='1.0.0')"

    )


