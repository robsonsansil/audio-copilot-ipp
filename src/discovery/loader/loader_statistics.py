"""

Audio Copilot



Device Discovery Engine



Driver loader statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class LoaderStatistics:

    """

    Representa as estatísticas de execução do

    Driver Loader.



    Esta implementação inicial fornece apenas

    contadores básicos do processo de carregamento

    dos Official Drivers.



    Futuramente esta classe poderá incluir:



    - tempo médio de carregamento;

    - tempo médio de descarregamento;

    - drivers carregados por fabricante;

    - drivers carregados por família;

    - tempo de permanência em cache;

    - estatísticas de recarregamento;

    - histórico de carregamentos.

    """



    load_attempts: int = 0

    loaded: int = 0

    failed: int = 0

    unloaded: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de carregamentos bem-sucedidos.



        Caso nenhuma tentativa tenha sido realizada,

        retorna 0.0.

        """



        if self.load_attempts == 0:

            return 0.0



        return self.loaded / self.load_attempts



    def failure_rate(self) -> float:

        """

        Retorna a taxa de falhas no carregamento.



        Caso nenhuma tentativa tenha sido realizada,

        retorna 0.0.

        """



        if self.load_attempts == 0:

            return 0.0



        return self.failed / self.load_attempts



    def unload_rate(self) -> float:

        """

        Retorna a taxa de descarregamentos.



        Caso nenhuma tentativa tenha sido realizada,

        retorna 0.0.

        """



        if self.load_attempts == 0:

            return 0.0



        return self.unloaded / self.load_attempts



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"load_attempts={self.load_attempts}, "

            f"loaded={self.loaded}, "

            f"failed={self.failed}, "

            f"unloaded={self.unloaded})"

        )






