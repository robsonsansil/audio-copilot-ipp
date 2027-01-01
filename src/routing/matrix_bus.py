"""
Audio Copilot 

Modelo de barramento
Matrix.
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


class MatrixBus(
    AudioBus,
):
    """
    Representa um barramento
    Matrix do console.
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
        barramento Matrix.
        """

        super().__init__(
            index=index,
            name=name,
            bus_type=AudioBusType.MATRIX,
            group=group,
            send_mode=send_mode,
            mute=mute,
            level=level,
            enabled=enabled,
            stereo=stereo,
            physical_output=physical_output,
        )

    def is_output(
        self,
    ) -> bool:
        """
        Verifica se a Matrix
        pertence ao grupo
        de saídas.
        """

        return (
            self.group
            == AudioBusGroup.OUTPUT
        )

    def __str__(
        self,
    ) -> str:
        """
        Retorna uma representação
        textual da Matrix.
        """

        return (
            f"{self.name} "
            f"(Matrix)"
        )


