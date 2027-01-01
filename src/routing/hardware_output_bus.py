"""
Audio Copilot 

Modelo de barramento
de saída física.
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


class HardwareOutputBus(
    AudioBus,
):
    """
    Representa uma saída
    física de áudio do
    console.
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
        stereo: bool = False,
        physical_output: str | None = (
            None
        ),
    ) -> None:
        """
        Inicializa uma saída
        física de áudio.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.HARDWARE_OUTPUT,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_hardware_output(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        representa uma saída
        física.
        """

        return (
            self.bus_type
            == AudioBusType.HARDWARE_OUTPUT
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
            f"(Hardware Output)"
        )


