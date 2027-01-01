"""
Audio Copilot 

Modelo de barramento
principal (Main LR).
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


class MainBus(
    AudioBus,
):
    """
    Representa o barramento
    principal de saída do
    console (Main LR).
    """

    def __init__(
        self,
        index: int,
        name: str = "Main LR",
        group: AudioBusGroup = (
            AudioBusGroup.MAIN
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
        barramento principal.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.MAIN,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_main(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        representa o Main.
        """

        return (
            self.bus_type
            == AudioBusType.MAIN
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
            f"(Main)"
        )


