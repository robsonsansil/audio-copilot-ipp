"""
Audio Copilot IPP

Destino de
monitoramento.
"""

from dataclasses import (
    dataclass,
)

from routing.audio_bus import (
    AudioBus,
)


@dataclass
class MonitorDestination:
    """
    Representa um destino
    de monitoramento do
    console.

    Um destino de monitoramento
    utiliza um barramento de
    Ã¡udio para enviar sinal a um
    mÃºsico, operador ou sistema.

    Esta classe abstrai a forma
    como diferentes fabricantes
    representam monitores,
    in-ears e demais destinos
    de monitoraÃ§Ã£o.
    """

    name: str

    destination_type: str

    recommendation_profile: (
        RecommendationProfile
        | None
    ) = None
    output_name: (
        str
        | None
    ) = None

    bus_name: (
        str
        | None
    ) = None

    physical_output: (
        str
        | None
    ) = None

    priority: int = 50

    enabled: bool = True

    def is_enabled(
        self,
    ) -> bool:
        """
        Informa se o destino
        estÃ¡ habilitado.
        """

        return (
            self.enabled
        )

