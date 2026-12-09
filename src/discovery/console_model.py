"""
Audio Copilot IPP

Modelo interno
do console.
"""

from dataclasses import (
    dataclass,
    field,
)

from discovery.audio_buses import (
    AudioBuses,
)

from discovery.console_capabilities import (
    ConsoleCapabilities,
)

from discovery.console_info import (
    ConsoleInfo,
)


@dataclass
class ConsoleModel:
    """
    Representa o modelo
    interno completo do
    console após a fase
    de Discovery.

    Toda a IA trabalha
    exclusivamente sobre
    esta estrutura,
    tornando-se
    independente do
    fabricante.
    """

    info: ConsoleInfo = field(
        default_factory=ConsoleInfo,
    )

    capabilities: (
        ConsoleCapabilities
    ) = field(
        default_factory=(
            ConsoleCapabilities
        ),
    )

    channels: list = field(
        default_factory=list,
    )

    audio_buses: (
        AudioBuses
    ) = field(
        default_factory=(
            AudioBuses
        ),
    )

    processors: list = field(
        default_factory=list,
    )

    routes: list = field(
        default_factory=list,
    )

    hardware_outputs: list = field(
        default_factory=list,
    )

    metadata: dict = field(
        default_factory=dict,
    )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        Console Model
        ainda não possui
        informações.
        """

        return (
            len(
                self.channels,
            )
            == 0
            and (
                self.audio_buses
                .is_empty()
            )
            and len(
                self.processors,
            )
            == 0
            and len(
                self.routes,
            )
            == 0
            and len(
                self.hardware_outputs,
            )
            == 0
        )