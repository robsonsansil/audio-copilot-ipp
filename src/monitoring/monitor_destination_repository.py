"""
Audio Copilot 

Repositório de
destinos de
monitoramento.
"""

from monitoring.monitor_destination import (
    MonitorDestination,
)
from routing.audio_bus import (
    AudioBus,
)
from monitoring.monitor_destination_type import (
    MonitorDestinationType,
)


class MonitorDestinationRepository:
    """
    Responsável por
    armazenar os destinos
    de monitoramento
    conhecidos pelo
    sistema.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        repositório.
        """

        self._destinations: list[
            MonitorDestination
        ] = []

    def add(
        self,
        destination: MonitorDestination,
    ) -> None:
        """
        Adiciona um destino
        de monitoramento.
        """

        self._destinations.append(
            destination,
        )

    def get_all(
        self,
    ) -> list[
        MonitorDestination
    ]:
        """
        Retorna todos os
        destinos de
        monitoramento.
        """

        return list(
            self._destinations,
        )

    def get_by_name(
        self,
        name: str,
    ) -> (
        MonitorDestination
        | None
    ):
        """
        Localiza um destino
        pelo nome.
        """

        for destination in (
            self._destinations
        ):

            if (
                destination.name.lower()
                == name.lower()
            ):
                return destination

        return None

    def get_by_type(
        self,
        destination_type:
        MonitorDestinationType,
    ) -> list[
        MonitorDestination
    ]:
        """
        Retorna todos os
        destinos de um
        determinado tipo.
        """

        return [
            destination
            for destination
            in self._destinations
            if (
                destination.destination_type
                == destination_type
            )
        ]

    def get_by_bus(
        self,
        bus: AudioBus,
    ) -> (
        MonitorDestination
        | None
    ):
        """
        Localiza um destino
        associado a um
        barramento.
        """

        for destination in (
            self._destinations
        ):

            if (
                destination.audio_bus
                == bus
            ):
                return destination

        return None

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        destinos de
        monitoramento.
        """

        self._destinations.clear()

    def count(
        self,
    ) -> int:
        """
        Retorna a quantidade
        de destinos de
        monitoramento.
        """

        return len(
            self._destinations,
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        repositório está
        vazio.
        """

        return (
            self.count()
            == 0
        )

