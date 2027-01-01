"""

Audio Copilot



Device Discovery Engine



Discovery integration result tests.

"""



from src.discovery.enums.discovery_state import (

    DiscoveryState,

)

from src.discovery.integration.integration_result import (

    IntegrationResult,

)





def test_default_values() -> None:

    """

    Deve criar o resultado com os valores padrão.

    """



    result = IntegrationResult()



    assert result.state == DiscoveryState.IDLE

    assert result.successful is False

    assert result.message == ""





def test_is_success_true() -> None:

    """

    Deve indicar quando a integração foi concluída

    com sucesso.

    """



    result = IntegrationResult(

        successful=True,

    )



    assert result.is_success() is True





def test_is_success_false() -> None:

    """

    Deve indicar quando a integração não foi concluída

    com sucesso.

    """



    result = IntegrationResult()



    assert result.is_success() is False





def test_has_message_true() -> None:

    """

    Deve indicar quando existe uma mensagem.

    """



    result = IntegrationResult(

        message="Integração concluída.",

    )



    assert result.has_message() is True





def test_has_message_false() -> None:

    """

    Deve indicar quando não existe mensagem.

    """



    result = IntegrationResult()



    assert result.has_message() is False





def test_reset() -> None:

    """

    Deve restaurar o resultado ao estado inicial.

    """



    result = IntegrationResult(

        state=DiscoveryState.COMPLETED,

        successful=True,

        message="OK",

    )



    result.reset()



    assert result.state == DiscoveryState.IDLE

    assert result.successful is False

    assert result.message == ""





def test_repr() -> None:

    """

    Deve retornar a representação textual do resultado.

    """



    result = IntegrationResult(

        state=DiscoveryState.COMPLETED,

        successful=True,

        message="Integração concluída.",

    )



    assert repr(result) == (

        "IntegrationResult("

        "state='completed', "

        "successful=True, "

        "message='Integração concluída.')"

    )


