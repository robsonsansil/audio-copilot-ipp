"""
Audio Copilot 

Modelo de barramento
AUX.
"""

from dataclasses import (
    dataclass,
)

from routing.audio_bus import (
    AudioBus,
)
from routing.audio_bus_group import (
    AudioBusGroup,
)
from routing.audio_bus_type import (
    AudioBusType,
)
from routing.send_mode import (
    SendMode,
)


class AuxBus(
    AudioBus,
):
    """
    Representa um barramento
    auxiliar (Aux) do console.
    """

    def __init__(
        self,
        index: int,
        name: str,
        group: AudioBusGroup = (
            AudioBusGroup.MONITOR
        ),
        send_mode: SendMode = (
            SendMode.PRE_FADER
        ),
        mute: bool = False,
        level: float = 0.0,
        enabled: bool = True,
        stereo: bool = False,
        physical_output: str | None = (
            None
        ),
    ) -> None:
        """
        Inicializa um
        barramento AUX.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.AUX,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_monitor(
        self,
    ) -> bool:
        """
        Verifica se o AUX
        pertence ao grupo
        de monitoramento.
        """

        return (
            self.group
            == AudioBusGroup.MONITOR
        )

    def __str__(
        self,
    ) -> str:
        """
        Retorna uma representação
        textual do barramento.
        """

        return (
            f"{self.name} "
            f"(Aux)"
        )


