"""

Audio Copilot



Device Discovery Engine



Discovery integration statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class IntegrationStatistics:

    """

    Representa as estatísticas de execução da

    integração do Device Discovery Engine.



    Esta implementação inicial fornece apenas

    contadores básicos das integrações realizadas.



    Futuramente esta classe poderá incluir:



    - tempo médio de integração;

    - tempo médio por componente;

    - componentes inicializados;

    - componentes com falha;

    - taxa de recuperação;

    - histórico de integrações;

    - métricas de desempenho;

    - estatísticas por versão da plataforma.

    """



    integrations: int = 0

    successful: int = 0

    failed: int = 0

    cancelled: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de integrações bem-sucedidas.



        Caso nenhuma integração tenha sido executada,

        retorna 0.0.

        """



        if self.integrations == 0:

            return 0.0



        return self.successful / self.integrations



    def failure_rate(self) -> float:

        """

        Retorna a taxa de falhas de integração.



        Caso nenhuma integração tenha sido executada,

        retorna 0.0.

        """



        if self.integrations == 0:

            return 0.0



        return self.failed / self.integrations



    def cancellation_rate(self) -> float:

        """

        Retorna a taxa de integrações canceladas.



        Caso nenhuma integração tenha sido executada,

        retorna 0.0.

        """



        if self.integrations == 0:

            return 0.0



        return self.cancelled / self.integrations



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"integrations={self.integrations}, "

            f"successful={self.successful}, "

            f"failed={self.failed}, "

            f"cancelled={self.cancelled})"

        )






