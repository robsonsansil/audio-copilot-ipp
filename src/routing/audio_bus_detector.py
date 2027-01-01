"""
Audio Copilot 

Detector de
barramentos de Ã¡udio.
"""

from routing.audio_bus import (
    AudioBus,
)
from routing.audio_bus_repository import (
    AudioBusRepository,
)


class AudioBusDetector:
    """
    ResponsÃ¡vel por detectar
    automaticamente os
    barramentos existentes
    em um console.

    Nesta Sprint a detecÃ§Ã£o
    ainda Ã© baseada no modelo
    interno do sistema.

    A leitura automÃ¡tica do
    estado do console serÃ¡
    implementada nas prÃ³ximas
    Sprints.
    """

    def detect(
        self,
        snapshot: dict | None,
    ) -> AudioBusRepository:
        """
        Detecta os barramentos
        presentes no Snapshot
        e retorna um repositório.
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

    def detect_first(
        self,
        repository: AudioBusRepository,
    ) -> AudioBus | None:
        """
        Retorna o primeiro
        barramento encontrado.
        """

        buses = self.detect(
            repository,
        )

        if buses:
            return buses[0]

        return None

    def has_bus(
        self,
        repository: AudioBusRepository,
    ) -> bool:
        """
        Verifica se existe
        pelo menos um
        barramento.
        """

        return (
            repository.count()
            > 0
        )

    def count(
        self,
        repository: AudioBusRepository,
    ) -> int:
        """
        Retorna a quantidade
        de barramentos
        disponÃ­veis.
        """

        return (
            repository.count()
        )


