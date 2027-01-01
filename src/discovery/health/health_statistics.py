"""

Audio Copilot



Device Discovery Engine



Health monitor statistics.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class HealthStatistics:

    """

    Representa as estatísticas de execução do

    Health Monitor.



    Esta implementação inicial fornece apenas

    contadores básicos das verificações de saúde.



    Futuramente esta classe poderá incluir:



    - tempo médio entre verificações;

    - tempo médio de resposta;

    - latência média;

    - perda média de pacotes;

    - dispositivos monitorados por fabricante;

    - histórico de monitoramentos;

    - disponibilidade por dispositivo.

    """



    monitored_devices: int = 0

    healthy_devices: int = 0

    unhealthy_devices: int = 0

    checks_performed: int = 0



    def health_rate(self) -> float:

        """

        Retorna a taxa de dispositivos saudáveis.



        Caso nenhum dispositivo tenha sido monitorado,

        retorna 0.0.

        """



        if self.monitored_devices == 0:

            return 0.0



        return self.healthy_devices / self.monitored_devices



    def unhealthy_rate(self) -> float:

        """

        Retorna a taxa de dispositivos não saudáveis.



        Caso nenhum dispositivo tenha sido monitorado,

        retorna 0.0.

        """



        if self.monitored_devices == 0:

            return 0.0



        return self.unhealthy_devices / self.monitored_devices



    def average_checks(self) -> float:

        """

        Retorna a média de verificações por dispositivo.



        Caso nenhum dispositivo tenha sido monitorado,

        retorna 0.0.

        """



        if self.monitored_devices == 0:

            return 0.0



        return self.checks_performed / self.monitored_devices



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"monitored_devices={self.monitored_devices}, "

            f"healthy_devices={self.healthy_devices}, "

            f"unhealthy_devices={self.unhealthy_devices}, "

            f"checks_performed={self.checks_performed})"

        )






