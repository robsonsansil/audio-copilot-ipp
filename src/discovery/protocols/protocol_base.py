"""

Audio Copilot



Device Discovery Engine



Discovery protocol base.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import (

    ProtocolType,

)

from src.discovery.models.discovery_result import (

    DiscoveryResult,

)





@dataclass(slots=True)

class ProtocolBase:

    """

    Classe base para todos os protocolos de descoberta

    suportados pelo Device Discovery Engine.



    Nesta implementação inicial a classe fornece apenas

    a estrutura institucional compartilhada entre os

    protocolos.



    Futuramente será responsável por:



    - abrir conexões de rede;

    - enviar pacotes de descoberta;

    - receber respostas;

    - identificar dispositivos;

    - produzir DiscoveryResult;

    - publicar eventos;

    - fornecer estatísticas de execução.

    """



    protocol: ProtocolType = ProtocolType.MANUAL

    enabled: bool = True



    def protocol_name(self) -> str:

        """

        Retorna o nome do protocolo.

        """



        return self.protocol.value



    def is_enabled(self) -> bool:

        """

        Indica se o protocolo está habilitado.

        """



        return self.enabled



    def enable(self) -> None:

        """

        Habilita o protocolo.

        """



        self.enabled = True



    def disable(self) -> None:

        """

        Desabilita o protocolo.

        """



        self.enabled = False



    def discover(self) -> DiscoveryResult:

        """

        Executa a descoberta utilizando o protocolo.



        Nesta implementação inicial apenas retorna

        um resultado vazio.

        """



        return DiscoveryResult()



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"protocol='{self.protocol.value}', "

            f"enabled={self.enabled})"

        )






