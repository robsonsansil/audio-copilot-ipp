"""
Audio Copilot 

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

    A Discovery Engine
    localiza um console
    compatível e delega
    ao ManufacturerAdapter
    toda a construção do
    ConsoleModel,
    mantendo a IA
    independente do
    fabricante.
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
        completa do
        console.

        Fluxo:

        Conexão

        ↓

        Identificação

        ↓

        Barramentos

        ↓

        Routing

        ↓

        Processadores

        ↓

        Recursos do
        fabricante

        ↓

        ConsoleModel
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
                not candidate
                .is_connected()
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

            report.console_model = (
                adapter.discover()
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

