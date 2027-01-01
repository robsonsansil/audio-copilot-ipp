"""

Audio Copilot



Device Discovery Engine



Discovery engine result.

"""



from dataclasses import dataclass, field



from src.discovery.enums.discovery_state import DiscoveryState

from src.discovery.models.discovered_device import DiscoveredDevice





@dataclass(slots=True)

class EngineResult:

    """

    Representa o resultado produzido por uma execução do

    Discovery Engine.



    Esta implementação inicial reúne apenas as

    informações básicas produzidas durante um ciclo

    completo de descoberta.



    Futuramente esta classe poderá incluir:



    - duração da execução;

    - horário de início e término;

    - estatísticas consolidadas;

    - protocolos executados;

    - drivers resolvidos;

    - conexões estabelecidas;

    - eventos publicados;

    - informações de diagnóstico.

    """



    state: DiscoveryState = DiscoveryState.IDLE

    devices: list[DiscoveredDevice] = field(default_factory=list)

    successful: bool = False



    def device_count(self) -> int:

        """

        Retorna a quantidade de dispositivos processados.

        """



        return len(self.devices)



    def has_devices(self) -> bool:

        """

        Indica se algum dispositivo foi processado.

        """



        return bool(self.devices)



    def is_success(self) -> bool:

        """

        Indica se a execução foi concluída com sucesso.

        """



        return self.successful



    def reset(self) -> None:

        """

        Reinicia o resultado da execução.

        """



        self.state = DiscoveryState.IDLE

        self.devices.clear()

        self.successful = False



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"state='{self.state.value}', "

            f"devices={len(self.devices)}, "

            f"successful={self.successful})"

        )






