"""

Audio Copilot



Device Discovery Engine



Version tests.

"""



from src.discovery.constants import (

    MODULE_NAME,

    MODULE_VERSION,

)

from src.discovery.version import (

    Version,

)





def test_default_values() -> None:

    """

    Deve criar a versão com os valores padrão.

    """



    version = Version()



    assert version.name == MODULE_NAME

    assert version.version == MODULE_VERSION





def test_module_name() -> None:

    """

    Deve retornar corretamente o nome do módulo.

    """



    version = Version()



    assert version.module_name() == MODULE_NAME





def test_module_version() -> None:

    """

    Deve retornar corretamente a versão do módulo.

    """



    version = Version()



    assert version.module_version() == MODULE_VERSION





def test_custom_values() -> None:

    """

    Deve permitir a criação com valores personalizados.

    """



    version = Version(

        name="Discovery",

        version="2.0.0",

    )



    assert version.name == "Discovery"

    assert version.version == "2.0.0"





def test_repr() -> None:

    """

    Deve retornar uma representação textual da versão.

    """



    version = Version()



    assert repr(version) == (

        "Version("

        f"name='{MODULE_NAME}', "

        f"version='{MODULE_VERSION}')"

    )


