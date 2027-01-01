"""
Audio Copilot 

RepositÃ³rio de
barramentos de Ã¡udio.
"""

from routing.audio_bus import (
    AudioBus,
)


class AudioBusRepository:
    """
    ResponsÃ¡vel por armazenar
    os barramentos de Ã¡udio
    conhecidos pelo sistema.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        repositÃ³rio.
        """

        self._buses: list[
            AudioBus
        ] = []

    def add(
        self,
        bus: AudioBus,
    ) -> None:
        """
        Adiciona um
        barramento.
        """

        self._buses.append(
            bus,
        )

    def get_all(
        self,
    ) -> list[
        AudioBus
    ]:
        """
        Retorna todos os
        barramentos.
        """

        return list(
            self._buses,
        )

    def get_by_index(
        self,
        index: int,
    ) -> AudioBus | None:
        """
        Localiza um barramento
        pelo Ã­ndice.
        """

        for bus in self._buses:

            if (
                bus.index
                == index
            ):
                return bus

        return None

    def get_by_name(
        self,
        name: str,
    ) -> AudioBus | None:
        """
        Localiza um barramento
        pelo nome.
        """

        for bus in self._buses:

            if (
                bus.name.lower()
                == name.lower()
            ):
                return bus

        return None

    def get_by_type(
        self,
        bus_type,
    ) -> list[
        AudioBus
    ]:
        """
        Retorna todos os
        barramentos de um
        determinado tipo.
        """

        return [
            bus
            for bus
            in self._buses
            if (
                bus.bus_type
                == bus_type
            )
        ]

    def get_by_group(
        self,
        group,
    ) -> list[
        AudioBus
    ]:
        """
        Retorna todos os
        barramentos de um
        determinado grupo.
        """

        return [
            bus
            for bus
            in self._buses
            if (
                bus.group
                == group
            )
        ]

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        barramentos.
        """

        self._buses.clear()

    def count(
        self,
    ) -> int:
        """
        Retorna a quantidade
        de barramentos.
        """

        return len(
            self._buses,
        )
    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o repositório
        está vazio.
        """

        return (
            self.count() == 0
        )


