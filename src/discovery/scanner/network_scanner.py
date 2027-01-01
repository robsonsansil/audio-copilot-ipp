"""

Audio Copilot



Device Discovery Engine



Network scanner.

"""



from dataclasses import dataclass, field



from src.discovery.enums.discovery_state import (

    DiscoveryState,

)

from src.discovery.enums.scan_mode import (

    ScanMode,

)

from src.discovery.models.discovery_result import (

    DiscoveryResult,

)





@dataclass(slots=True)

class NetworkScanner:

    """

    Responsável pela execução dos processos de

    descoberta de consoles na rede.



    Nesta implementação inicial a classe fornece apenas

    a estrutura institucional do Scanner.



    Futuramente será responsável por:



    - executar scans manuais;

    - executar scans automáticos;

    - executar scans periódicos;

    - utilizar múltiplos protocolos de descoberta;

    - identificar consoles encontradas;

    - alimentar o Device Registry;

    - gerar estatísticas;

    - publicar eventos durante a descoberta.

    """



    mode: ScanMode = ScanMode.MANUAL

    state: DiscoveryState = DiscoveryState.IDLE

    running: bool = False

    results: list[DiscoveryResult] = field(default_factory=list)



    def start(self) -> None:

        """

        Inicia o processo de descoberta.

        """



        self.running = True

        self.state = DiscoveryState.STARTING



    def stop(self) -> None:

        """

        Interrompe o processo de descoberta.

        """



        self.running = False

        self.state = DiscoveryState.IDLE



    def scan(self) -> DiscoveryResult:

        """

        Executa um processo de descoberta.



        Nesta implementação inicial apenas retorna

        um resultado vazio.

        """



        self.state = DiscoveryState.SCANNING



        result = DiscoveryResult(

            state=DiscoveryState.COMPLETED

        )



        self.results.append(result)



        self.state = DiscoveryState.COMPLETED



        return result



    def last_result(self) -> DiscoveryResult | None:

        """

        Retorna o último resultado de descoberta.

        """



        if not self.results:

            return None



        return self.results[-1]



    def result_count(self) -> int:

        """

        Retorna a quantidade de resultados armazenados.

        """



        return len(self.results)



    def clear_results(self) -> None:

        """

        Remove todos os resultados armazenados.

        """



        self.results.clear()



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"mode='{self.mode.value}', "

            f"state='{self.state.value}', "

            f"running={self.running}, "

            f"results={len(self.results)})"

        )






