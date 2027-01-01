"""
Audio Copilot 

Modelo base para
barramentos de áudio.
"""

from dataclasses import (
    dataclass,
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


@dataclass(
    frozen=True,
)
class AudioBus:
    """
    Representa um barramento
    de áudio de qualquer
    console suportado.
    """

    index: int

    name: str

    bus_type: AudioBusType

    group: AudioBusGroup

    send_mode: SendMode = (
        SendMode.UNKNOWN
    )

    mute: bool = False

    level: float = 0.0

    enabled: bool = True

    stereo: bool = False

    physical_output: str | None = (
        None
    )

    def is_main(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        é do tipo Main.
        """

        return (
            self.bus_type
            == AudioBusType.MAIN
        )

    def is_aux(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        é do tipo Auxiliar.
        """

        return (
            self.bus_type
            == AudioBusType.AUX
        )

    def is_matrix(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        é do tipo Matrix.
        """

        return (
            self.bus_type
            == AudioBusType.MATRIX
        )

    def is_fx(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        é do tipo FX.
        """

        return (
            self.bus_type
            == AudioBusType.FX
        )

    def is_enabled(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        está habilitado.
        """

        return self.enabled

    def is_muted(
        self,
    ) -> bool:
        """
        Verifica se o barramento
        está mutado.
        """

        return self.mute

    def is_pre_fader(
        self,
    ) -> bool:
        """
        Verifica se o envio
        ocorre antes do fader.
        """

        return (
            self.send_mode
            == SendMode.PRE_FADER
        )

    def is_post_fader(
        self,
    ) -> bool:
        """
        Verifica se o envio
        ocorre após o fader.
        """

        return (
            self.send_mode
            == SendMode.POST_FADER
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
            f"({self.bus_type})"
        )

