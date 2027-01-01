"""

Audio Copilot



Device Discovery Engine



Driver resolver result.

"""



from dataclasses import dataclass



from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





@dataclass(slots=True)

class ResolverResult:

    """

    Representa o resultado produzido pelo processo de

    resolução de Official Drivers.



    Esta implementação inicial reúne apenas as

    informações básicas geradas pelo Driver Resolver.



    Futuramente esta classe poderá incluir:



    - nível de compatibilidade;

    - versão mínima suportada;

    - versão recomendada;

    - motivo da incompatibilidade;

    - lista de drivers candidatos;

    - tempo de resolução;

    - diagnósticos do processo.

    """



    device: DiscoveredDevice | None = None

    driver_name: str = ""

    compatible: bool = False



    def has_driver(self) -> bool:

        """

        Indica se um driver foi localizado.

        """



        return bool(self.driver_name)



    def is_compatible(self) -> bool:

        """

        Indica se o driver localizado é compatível.

        """



        return self.compatible



    def reset(self) -> None:

        """

        Reinicia o resultado da resolução.

        """



        self.device = None

        self.driver_name = ""

        self.compatible = False



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"driver_name='{self.driver_name}', "

            f"compatible={self.compatible})"

        )






