"""
Audio Copilot 

Modelo de barramento
Recording.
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


class RecordingBus(
    AudioBus,
):
    """
    Representa um barramento
    destinado à gravação
    de áudio.
    """

    def __init__(
        self,
        index: int,
        name: str,
        group: AudioBusGroup = (
            AudioBusGroup.RECORDING
        ),
        send_mode: SendMode = (
            SendMode.POST_FADER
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
        barramento de
        gravação.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.RECORDING,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_recording(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        pertence ao grupo de
        gravação.
        """

        return (
            self.group
            == AudioBusGroup.RECORDING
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
            f"(Recording)"
        )


