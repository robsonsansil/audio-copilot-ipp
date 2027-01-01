"""

Audio Copilot



Device Discovery Engine



Driver resolver statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class ResolverStatistics:

    """

    Representa as estatísticas de execução do

    Driver Resolver.



    Esta implementação inicial fornece apenas

    contadores básicos do processo de resolução

    de Official Drivers.



    Futuramente esta classe poderá incluir:



    - tempo médio de resolução;

    - drivers por fabricante;

    - drivers por família;

    - taxa de compatibilidade;

    - taxa de incompatibilidade;

    - histórico de resoluções;

    - estatísticas por versão de firmware.

    """



    resolved: int = 0

    compatible: int = 0

    incompatible: int = 0

    unresolved: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de resoluções compatíveis.



        Caso nenhuma resolução tenha sido executada,

        retorna 0.0.

        """



        if self.resolved == 0:

            return 0.0



        return self.compatible / self.resolved



    def failure_rate(self) -> float:

        """

        Retorna a taxa de resoluções incompatíveis.



        Caso nenhuma resolução tenha sido executada,

        retorna 0.0.

        """



        if self.resolved == 0:

            return 0.0



        return self.incompatible / self.resolved



    def unresolved_rate(self) -> float:

        """

        Retorna a taxa de resoluções não concluídas.



        Caso nenhuma resolução tenha sido executada,

        retorna 0.0.

        """



        if self.resolved == 0:

            return 0.0



        return self.unresolved / self.resolved



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"resolved={self.resolved}, "

            f"compatible={self.compatible}, "

            f"incompatible={self.incompatible}, "

            f"unresolved={self.unresolved})"

        )






