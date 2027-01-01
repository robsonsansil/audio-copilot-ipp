"""
Audio Copilot 

Mapeador de
destinos de
monitoramento.
"""

from monitoring.monitor_destination import (
    MonitorDestination,
)

from monitoring.monitor_destination_repository import (
    MonitorDestinationRepository,
)

from monitoring.monitor_destination_type import (
    MonitorDestinationType,
)


class MonitorDestinationMapper:
    """
    Responsável por converter
    informações provenientes
    do console em objetos
    MonitorDestination.

    Nesta Sprint o mapeamento
    ainda é simplificado e
    independente do fabricante.
    """

    def map(
        self,
        snapshot: dict | None,
    ) -> MonitorDestinationRepository:
        """
        Converte um snapshot
        do console para um
        repositório de destinos
        de monitoramento.
        """

        repository = (
            MonitorDestinationRepository()
        )

        if (
            snapshot
            is None
        ):
            return repository

        destinations = (
            snapshot.get(
                "destinations",
                [],
            )
        )

        for data in destinations:

            if isinstance(
                data,
                MonitorDestination,
            ):

                repository.add(
                    data,
                )

                continue

            repository.add(
                self.create(
                    name=data.get(
                        "name",
                        "",
                    ),
                    destination_type=data.get(
                        "destination_type",
                        MonitorDestinationType.BAND_MONITOR,
                    ),
                    priority=data.get(
                        "priority",
                        50,
                    ),
                    recommendation_profile=data.get(
                        "recommendation_profile",
                    ),
                    physical_output=data.get(
                        "physical_output",
                    ),
                    output_name=data.get(
                        "output_name",
                    ),
                    bus_name=data.get(
                        "bus_name",
                    ),
                )
            )

        return repository

    def create(
        self,
        name: str,
        destination_type=(
            MonitorDestinationType.BAND_MONITOR
        ),
        priority: int = 50,
        recommendation_profile=None,
        physical_output: (
            str | None
        ) = None,
        output_name: (
            str | None
        ) = None,
        bus_name: (
            str | None
        ) = None,
    ) -> MonitorDestination:
        """
        Cria um objeto
        MonitorDestination.
        """

        return (
            MonitorDestination(
                name=name,
                destination_type=destination_type,
                recommendation_profile=(
                    recommendation_profile
                ),
                physical_output=(
                    physical_output
                ),
                output_name=(
                    output_name
                ),
                bus_name=(
                    bus_name
                ),
                priority=priority,
            )
        )


