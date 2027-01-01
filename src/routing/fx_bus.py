"""
Audio Copilot 

Modelo de barramento
FX.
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


class FxBus(
    AudioBus,
):
    """
    Representa um barramento
    destinado ao envio de
    efeitos (FX).
    """

    def __init__(
        self,
        index: int,
        name: str,
        group: AudioBusGroup = (
            AudioBusGroup.EFFECTS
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
        barramento FX.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.FX,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_effects(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        pertence ao grupo de
        efeitos.
        """

        return (
            self.group
            == AudioBusGroup.EFFECTS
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
            f"(FX)"
        )


