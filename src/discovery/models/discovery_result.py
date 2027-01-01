"""

Audio Copilot



Device Discovery Engine



Discovery result model.

"""



from dataclasses import dataclass, field



from src.discovery.enums.discovery_state import DiscoveryState

from src.discovery.models.discovered_device import DiscoveredDevice

from src.discovery.models.discovery_statistics import (

    DiscoveryStatistics,

)





@dataclass(slots=True)

class DiscoveryResult:

    """

    Representa o resultado de uma operação de descoberta

    executada pelo Device Discovery Engine.



    Esta implementação inicial reúne todas as informações

    produzidas durante um processo de scan.



    Futuramente esta classe poderá incluir:



    - duração da descoberta;

    - horário de início e término;

    - protocolos utilizados;

    - mensagens de diagnóstico;

    - eventos gerados;

    - informações de desempenho.

    """



    state: DiscoveryState = DiscoveryState.IDLE

    devices: list[DiscoveredDevice] = field(default_factory=list)

    statistics: DiscoveryStatistics = field(

        default_factory=DiscoveryStatistics

    )



    def device_count(self) -> int:

        """

        Retorna a quantidade de dispositivos encontrados.

        """



        return len(self.devices)



    def is_success(self) -> bool:

        """

        Indica se a descoberta foi concluída com sucesso.

        """



        return self.state == DiscoveryState.COMPLETED



    def has_devices(self) -> bool:

        """

        Indica se algum dispositivo foi encontrado.

        """



        return bool(self.devices)



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"state='{self.state.value}', "

            f"devices={len(self.devices)}, "

            f"statistics={self.statistics})"

        )






