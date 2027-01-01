"""
Audio Copilot 

Mapeador de
barramentos de Ã¡udio.
"""

from routing.audio_bus import (
    AudioBus,
)
from routing.audio_bus_repository import (
    AudioBusRepository,
)
from routing.aux_bus import (
    AuxBus,
)
from routing.broadcast_bus import (
    BroadcastBus,
)
from routing.fx_bus import (
    FxBus,
)
from routing.hardware_output_bus import (
    HardwareOutputBus,
)
from routing.headphone_bus import (
    HeadphoneBus,
)
from routing.main_bus import (
    MainBus,
)
from routing.matrix_bus import (
    MatrixBus,
)
from routing.recording_bus import (
    RecordingBus,
)
from routing.streaming_bus import (
    StreamingBus,
)


class AudioBusMapper:
    """
    ResponsÃ¡vel por converter
    informaÃ§Ãµes do console em
    objetos AudioBus.

    Nesta Sprint o mapeamento
    ainda Ã© manual.

    A leitura automÃ¡tica serÃ¡
    implementada nas prÃ³ximas
    Sprints.
    """

    def map(
        self,
        snapshot: dict | None,
    ) -> AudioBusRepository:
        """
        Converte um Snapshot em um
        repositório de barramentos.
        """

        repository = (
            AudioBusRepository()
        )

        if not snapshot:
            return repository

        buses = snapshot.get(
            "buses",
            [],
        )

        for bus in buses:

            repository.add(
                bus,
            )

        return repository

    def create_main(
        self,
        index: int,
        name: str,
    ) -> MainBus:
        """
        Cria um barramento
        Main.
        """

        return MainBus(
            index=index,
            name=name,
        )

    def create_aux(
        self,
        index: int,
        name: str,
    ) -> AuxBus:
        """
        Cria um barramento
        AUX.
        """

        return AuxBus(
            index=index,
            name=name,
        )

    def create_matrix(
        self,
        index: int,
        name: str,
    ) -> MatrixBus:
        """
        Cria um barramento
        Matrix.
        """

        return MatrixBus(
            index=index,
            name=name,
        )

    def create_fx(
        self,
        index: int,
        name: str,
    ) -> FxBus:
        """
        Cria um barramento
        FX.
        """

        return FxBus(
            index=index,
            name=name,
        )

    def create_broadcast(
        self,
        index: int,
        name: str,
    ) -> BroadcastBus:
        """
        Cria um barramento
        Broadcast.
        """

        return BroadcastBus(
            index=index,
            name=name,
        )

    def create_recording(
        self,
        index: int,
        name: str,
    ) -> RecordingBus:
        """
        Cria um barramento
        Recording.
        """

        return RecordingBus(
            index=index,
            name=name,
        )

    def create_streaming(
        self,
        index: int,
        name: str,
    ) -> StreamingBus:
        """
        Cria um barramento
        Streaming.
        """

        return StreamingBus(
            index=index,
            name=name,
        )

    def create_headphones(
        self,
        index: int,
        name: str,
    ) -> HeadphoneBus:
        """
        Cria um barramento
        Headphones.
        """

        return HeadphoneBus(
            index=index,
            name=name,
        )

    def create_hardware_output(
        self,
        index: int,
        name: str,
    ) -> HardwareOutputBus:
        """
        Cria um barramento
        de saÃ­da fÃ­sica.
        """

        return HardwareOutputBus(
            index=index,
            name=name,
        )


