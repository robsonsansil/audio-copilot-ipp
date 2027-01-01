"""

Audio Copilot



Device Discovery Engine



Discovery statistics model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class DiscoveryStatistics:

    """

    Representa as estatísticas de execução do

    Device Discovery Engine.



    Esta implementação inicial fornece apenas

    contadores básicos da operação de descoberta.



    Futuramente esta classe poderá incluir:



    - tempo total do scan;

    - tempo médio de descoberta;

    - estatísticas por protocolo;

    - consoles por fabricante;

    - taxa de sucesso;

    - taxa de falhas;

    - histórico de execuções.

    """



    scanned_devices: int = 0

    discovered_devices: int = 0

    identified_devices: int = 0

    connected_devices: int = 0

    failed_devices: int = 0



    def success_rate(self) -> float:

        """

        Retorna a taxa de sucesso da descoberta.



        Caso nenhum dispositivo tenha sido analisado,

        retorna 0.0.

        """



        if self.scanned_devices == 0:

            return 0.0



        return self.discovered_devices / self.scanned_devices



    def failure_rate(self) -> float:

        """

        Retorna a taxa de falhas da descoberta.



        Caso nenhum dispositivo tenha sido analisado,

        retorna 0.0.

        """



        if self.scanned_devices == 0:

            return 0.0



        return self.failed_devices / self.scanned_devices



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"scanned_devices={self.scanned_devices}, "

            f"discovered_devices={self.discovered_devices}, "

            f"identified_devices={self.identified_devices}, "

            f"connected_devices={self.connected_devices}, "

            f"failed_devices={self.failed_devices})"

        )






