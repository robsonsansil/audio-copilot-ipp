"""

Audio Copilot



Device Discovery Engine



Discovery integration result.

"""



from dataclasses import dataclass



from src.discovery.enums.discovery_state import (

    DiscoveryState,

)





@dataclass(slots=True)

class IntegrationResult:

    """

    Representa o resultado produzido pelo processo de

    integração entre os componentes do Device Discovery

    Engine.



    Esta implementação inicial reúne apenas as

    informações básicas da integração.



    Futuramente esta classe poderá incluir:



    - duração da integração;

    - componentes inicializados;

    - componentes com falha;

    - eventos publicados;

    - estatísticas consolidadas;

    - diagnósticos completos;

    - informações de rollback;

    - detalhes de compatibilidade.

    """



    state: DiscoveryState = DiscoveryState.IDLE

    successful: bool = False

    message: str = ""



    def is_success(self) -> bool:

        """

        Indica se a integração foi concluída

        com sucesso.

        """



        return self.successful



    def has_message(self) -> bool:

        """

        Indica se existe uma mensagem associada

        ao resultado.

        """



        return bool(self.message)



    def reset(self) -> None:

        """

        Reinicia o resultado da integração.

        """



        self.state = DiscoveryState.IDLE

        self.successful = False

        self.message = ""



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"state='{self.state.value}', "

            f"successful={self.successful}, "

            f"message='{self.message}')"

        )






