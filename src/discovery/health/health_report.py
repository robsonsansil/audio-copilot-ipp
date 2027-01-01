"""

Audio Copilot



Device Discovery Engine



Health report.

"""



from dataclasses import dataclass



from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





@dataclass(slots=True)

class HealthReport:

    """

    Representa um relatório de saúde produzido pelo

    Health Monitor para uma console descoberta.



    Esta implementação inicial reúne apenas as

    informações básicas do estado de saúde de um

    dispositivo.



    Futuramente esta classe poderá incluir:



    - horário da coleta;

    - latência;

    - perda de pacotes;

    - jitter;

    - tempo online;

    - utilização da conexão;

    - temperatura do equipamento;

    - informações de diagnóstico.

    """



    device: DiscoveredDevice | None = None

    healthy: bool = False

    message: str = ""



    def has_device(self) -> bool:

        """

        Indica se existe um dispositivo associado ao relatório.

        """



        return self.device is not None



    def is_healthy(self) -> bool:

        """

        Indica se o dispositivo encontra-se saudável.

        """



        return self.healthy



    def reset(self) -> None:

        """

        Reinicia o relatório de saúde.

        """



        self.device = None

        self.healthy = False

        self.message = ""



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"healthy={self.healthy}, "

            f"message='{self.message}')"

        )






