"""
Audio Copilot IPP

Console
Discovery
Engine.
"""

from time import (
    perf_counter,
)

from discovery.discovery_report import (
    DiscoveryReport,
)

from discovery.manufacturer_registry import (
    ManufacturerRegistry,
)


class ConsoleDiscoveryEngine:
    """
    Responsável pela
    descoberta completa
    do console.
    """

    def __init__(
        self,
        registry: ManufacturerRegistry,
    ) -> None:
        """
        Inicializa a
        engine com o
        registro de
        fabricantes.
        """

        self.registry = (
            registry
        )

    def discover(
        self,
    ) -> DiscoveryReport:
        """
        Executa a
        descoberta
        automática do
        console.
        """

        start = (
            perf_counter()
        )

        report = (
            DiscoveryReport()
        )

        adapter = None

        for candidate in (
            self.registry.adapters()
        ):

            connected = (
                candidate.connect()
            )

            if (
                not connected
            ):

                continue

            if (
                not candidate.is_connected()
            ):

                candidate.disconnect()

                continue

            adapter = (
                candidate
            )

            break

        if (
            adapter is None
        ):

            report.success = (
                False
            )

            report.errors.append(
                (
                    "Nenhum console "
                    "compatível foi "
                    "encontrado."
                )
            )

        else:

            console_model = (
                adapter.discover()
            )

            report.console_model = (
                console_model
            )

            report.success = (
                True
            )

            adapter.disconnect()

        report.duration_ms = int(
            (
                perf_counter()
                - start
            )
            * 1000
        )

        return (
            report
        )