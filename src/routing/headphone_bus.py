"""
Audio Copilot 

Modelo de barramento
Headphones.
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


class HeadphoneBus(
    AudioBus,
):
    """
    Representa um barramento
    destinado à saída para
    fones de ouvido.
    """

    def __init__(
        self,
        index: int,
        name: str,
        group: AudioBusGroup = (
            AudioBusGroup.OUTPUT
        ),
        send_mode: SendMode = (
            SendMode.FIXED
        ),
        mute: bool = False,
        level: float = 0.0,
        enabled: bool = True,
        stereo: bool = True,
        physical_output: str | None = (
            None
        ),
    ) -> None:
        """
        Inicializa um
        barramento para
        Headphones.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.HEADPHONES,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_headphone(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        pertence à saída de
        fones de ouvido.
        """

        return (
            self.bus_type
            == AudioBusType.HEADPHONES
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
            f"(Headphones)"
        )


