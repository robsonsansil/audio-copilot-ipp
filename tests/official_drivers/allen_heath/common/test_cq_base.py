"""

Testes da classe base da série CQ do Plugin Oficial

Allen & Heath.

"""



from src.official_drivers.allen_heath.common.cq_base import (

    CQBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





def create_console() -> CQBase:

    """

    Cria uma console de teste.

    """



    return CQBase(

        console=ConsoleInfo(

            manufacturer="Allen & Heath",

            family="CQ Series",

            model="CQ-12T",

            protocol="CQ",

            firmware="1.0.0",

            description="Allen & Heath CQ-12T",

        )

    )





def test_should_create_cq_base() -> None:

    """

    Deve criar a classe base da série CQ.

    """



    console = create_console()



    assert console.manufacturer == "Allen & Heath"

    assert console.family == "CQ Series"

    assert console.model == "CQ-12T"

    assert console.protocol == "CQ"

    assert console.firmware == "1.0.0"

    assert console.description == "Allen & Heath CQ-12T"





def test_should_return_console_info() -> None:

    """

    Deve retornar as informações da console.

    """



    console = create_console()



    info = console.console_info()



    assert isinstance(info, ConsoleInfo)

    assert info.manufacturer == "Allen & Heath"

    assert info.family == "CQ Series"

    assert info.model == "CQ-12T"





def test_should_support_its_model() -> None:

    """

    Deve reconhecer o próprio modelo.

    """



    console = create_console()



    assert console.supports_model("CQ-12T") is True

    assert console.supports_model("CQ-18T") is False





def test_should_return_identifier() -> None:

    """

    Deve retornar o identificador da console.

    """



    console = create_console()



    assert (

        console.identifier()

        == "Allen & Heath CQ Series CQ-12T"

    )





def test_should_have_expected_repr() -> None:

    """

    Deve gerar a representação textual esperada.

    """



    console = create_console()



    assert repr(console) == (

        "CQBase("

        "model='CQ-12T', "

        "family='CQ Series')"

    )


